"""Robustness, sensitivity, and model-comparison suite for the TTE model.

Imports core calibration, ODE integration, and style utilities from
``tte_sim.py`` without altering any ``tte_sim.py`` outputs, and writes new
diagnostic tables, figures, and ``results_robustness.json`` to
``tte_paper/out/``.

Implements seven analyses:
  1. Pairs bootstrap over the 12 tasks (B = 1000 target) ->
     ``table_bootstrap.csv``, ``fig_tte8_bootstrap.png``.
  2. Leave-one-task-out (LOO) and in-sample comparison across five models
     (FL-TTE, myopic TTE, static logit on R, Mansfield/Griliches diffusion,
     and unconstrained (x, y, z) logit) ->
     ``table_model_comparison.csv``, ``fig_tte9_loo.png``.
  3. Main-model residuals by production stage group ->
     ``table_residuals_stage.csv``.
  4. Task-selection parameter & 2041-displacement sensitivity across LOO folds ->
     ``table_loo_params.csv``.
  5. Workforce-share Dirichlet sensitivity (K = 300, CV ~ 20%, 2000 draws) ->
     ``table_weights_sensitivity.csv``.
  6. Exact nonlinear free-energy TTE vs linear-quadratic (LQ) uniform-mode ODE
     for zeta in {0.5, 1.0} along the 2014->2041 baseline and Dec-2026 step ->
     ``table_fe_vs_lq.csv``.
  7. Consolidated JSON summary -> ``results_robustness.json``.
"""

from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.special import expit, logit
from scipy.stats import spearmanr

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import tte_sim  # noqa: E402

SEED_BOOTSTRAP = 202606
SEED_WEIGHTS = 202607

B_TARGET = 1000
N_WEIGHT_DRAWS = 2000
DIRICHLET_K = 300.0  # Gives median task share CV ~ 20.3% (mean CV ~ 21.4%)

STAGE_GROUPS: list[tuple[str, list[int]]] = [
    ("Cutting", [1, 2, 5]),
    ("Knitting", [3]),
    ("Sewing", [4, 7, 11]),
    ("Finishing/Packing", [6, 8, 12]),
    ("Washing/QC", [9, 10]),
]


# ---------------------------------------------------------------------------
# Exact scalar reduction for overdamped uniform-mode offset u(t; h, tau)
# ---------------------------------------------------------------------------


def _psi_h_scalar(t: float, h: float) -> float:
    """Fast pure-scalar evaluation of tte_sim.psi_h_value for medium baseline."""
    if h <= 1e-12:
        if t < tte_sim.T_STEP_2018:
            return tte_sim.PSI_2013
        if t < tte_sim.T_STEP_2023:
            return tte_sim.PSI_2018
        if t < tte_sim.T_STEP_2026:
            return tte_sim.PSI_2023
        return tte_sim.PSI_2026 + tte_sim.DRIFT_G * (t - tte_sim.T_STEP_2026)

    def _antideriv(x: float) -> float:
        if x < tte_sim.T_STEP_2018:
            return tte_sim.PSI_2013 * (x - tte_sim.T_STEP_2018)
        if x < tte_sim.T_STEP_2023:
            return tte_sim.PSI_2018 * (x - tte_sim.T_STEP_2018)
        if x < tte_sim.T_STEP_2026:
            return tte_sim._F_AT_2023 + tte_sim.PSI_2023 * (x - tte_sim.T_STEP_2023)
        dx = x - tte_sim.T_STEP_2026
        return tte_sim._F_AT_2026 + tte_sim.PSI_2026 * dx + 0.5 * tte_sim.DRIFT_G * dx * dx

    return (_antideriv(t + h) - _antideriv(t)) / h


def eval_effective_offset_exact(
    t_targets: list[float] | np.ndarray,
    h: float,
    tau: float = 1.0,
) -> np.ndarray:
    """Exact solution u(t) of tau*u' + u = psi_h(t), u(2014) = psi_h(2014).

    Because theta_i(t) = (u(t) - R_i) / s for the overdamped uniform mode,
    evaluating u(t) once per (h, tau) is algebraically identical to integrating
    tte_sim.solve_tasks_ode across all tasks and any s > 0.
    """
    t_arr = [float(x) for x in t_targets]
    t_max = max(t_arr)
    segs = tte_sim._regime_segments(tte_sim.T_START, t_max, h=h)
    pts_raw = sorted({s[0] for s in segs} | {s[1] for s in segs} | set(t_arr))
    pts: list[float] = [pts_raw[0]]
    for p in pts_raw[1:]:
        if p - pts[-1] > 1e-12:
            pts.append(p)

    u = _psi_h_scalar(tte_sim.T_START, h)
    out: dict[float, float] = {}
    for tt in t_arr:
        if abs(tt - pts[0]) <= 1e-12:
            out[tt] = u

    for a0, b0 in zip(pts[:-1], pts[1:]):
        dt = b0 - a0
        # psi_h is at most quadratic on each break-free segment; interior nodes
        # at 0.1, 0.5, 0.9 avoid jump-boundary ambiguity when h == 0.
        v1 = _psi_h_scalar(a0 + 0.1 * dt, h)
        v2 = _psi_h_scalar(a0 + 0.5 * dt, h)
        v3 = _psi_h_scalar(a0 + 0.9 * dt, h)
        c2 = (v1 - 2.0 * v2 + v3) / (0.32 * dt * dt)
        c1 = (v3 - v1) / (0.8 * dt) - c2 * dt
        c0 = v2 - 0.5 * c1 * dt - 0.25 * c2 * dt * dt
        a2 = c2
        a1 = c1 - 2.0 * tau * a2
        a0_coef = c0 - tau * a1
        u = (u - a0_coef) * math.exp(-dt / tau) + a0_coef + a1 * dt + a2 * dt * dt
        for tt in t_arr:
            if abs(tt - b0) <= 1e-12:
                out[tt] = u

    return np.array([out[tt] for tt in t_arr], dtype=float)


def fit_fl_tte_fast(
    r_vec: np.ndarray,
    y_obs: np.ndarray,
    tau_fixed: float = 1.0,
) -> tuple[bool, float, float, float, np.ndarray]:
    """Fit FL-TTE (s, h) by NLLS on logit residuals matching tte_sim._fit_overdamped_sh."""
    if np.ptp(r_vec) < 1e-12:
        return False, float("nan"), float("nan"), float("nan"), np.array([])

    def resid_fn(p: np.ndarray) -> np.ndarray:
        u_obs = float(eval_effective_offset_exact([tte_sim.T_OBS], float(p[1]), tau=tau_fixed)[0])
        return y_obs - (u_obs - r_vec) / float(p[0])

    best = None
    for x0 in ([0.55, 3.5], [0.55, 1.0], [0.55, 6.0], [0.80, 2.5], [0.35, 4.5]):
        try:
            cand = least_squares(
                resid_fn,
                x0=x0,
                bounds=([0.05, 0.0], [5.0, 7.0]),
                jac="3-point",
                diff_step=1e-5,
                ftol=1e-12,
                xtol=1e-12,
                gtol=1e-12,
            )
        except Exception:
            continue
        if cand.success and np.all(np.isfinite(cand.x)):
            if best is None or cand.cost < best.cost:
                best = cand

    if best is None or not best.success:
        return False, float("nan"), float("nan"), float("nan"), np.array([])

    s_hat = float(best.x[0])
    h_hat = float(best.x[1])
    u_obs = float(eval_effective_offset_exact([tte_sim.T_OBS], h_hat, tau=tau_fixed)[0])
    y_pred = (u_obs - r_vec) / s_hat
    return True, s_hat, h_hat, u_obs, y_pred


def fit_myopic_fast(
    r_vec: np.ndarray,
    y_obs: np.ndarray,
    tau_fixed: float = 1.0,
) -> tuple[float, float, np.ndarray]:
    """Fit myopic TTE (h=0, s only) matching tte_sim._fit_myopic_s."""
    u0 = float(eval_effective_offset_exact([tte_sim.T_OBS], 0.0, tau=tau_fixed)[0])

    def resid_fn(p: np.ndarray) -> np.ndarray:
        return y_obs - (u0 - r_vec) / float(p[0])

    best = None
    for x0 in ([0.65], [0.40], [1.20]):
        cand = least_squares(
            resid_fn,
            x0=x0,
            bounds=([0.05], [5.0]),
            jac="3-point",
            diff_step=1e-5,
            ftol=1e-12,
            xtol=1e-12,
            gtol=1e-12,
        )
        if best is None or cand.cost < best.cost:
            best = cand
    assert best is not None
    s_hat = float(best.x[0])
    y_pred = (u0 - r_vec) / s_hat
    return s_hat, u0, y_pred


def compute_displacement_at_years(
    r_orig: np.ndarray,
    w_i: np.ndarray,
    f_share: np.ndarray,
    s: float,
    h: float,
    years: tuple[float, ...] = (2031.0, 2041.0),
    tau: float = 1.0,
) -> dict[float, tuple[float, float]]:
    """Compute displaced total and female workers (millions) on original 12 tasks."""
    t_query = [tte_sim.T_OBS, *years]
    u_vals = eval_effective_offset_exact(t_query, h=h, tau=tau)
    a_obs_model = expit((u_vals[0] - r_orig) / s)
    denom = np.maximum(1.0 - a_obs_model, 1e-12)
    out: dict[float, tuple[float, float]] = {}
    for idx, yr in enumerate(years, start=1):
        a_yr = expit((u_vals[idx] - r_orig) / s)
        dw_i = w_i * (a_yr - a_obs_model) / denom
        out[yr] = (float(np.sum(dw_i) / 1e6), float(np.sum(dw_i * f_share) / 1e6))
    return out


def verify_fast_equivalence(tasks_df: pd.DataFrame, fit_main: dict[str, Any]) -> None:
    """Assert fast exact solver matches tte_sim.solve_tasks_ode and run_scenario."""
    r_vec = tasks_df["R_i"].to_numpy(dtype=float)
    a_obs = tasks_df["observed_adoption"].to_numpy(dtype=float)
    y_obs = logit(a_obs)
    w_i = tasks_df["workforce_share"].to_numpy(dtype=float) * tte_sim.WORKFORCE_TOTAL
    f_share = tasks_df["female_share"].to_numpy(dtype=float)

    ok, s_f, h_f, u_f, _ = fit_fl_tte_fast(r_vec, y_obs, tau_fixed=1.0)
    assert ok
    assert abs(s_f - float(fit_main["s"])) < 1e-9
    assert abs(h_f - float(fit_main["h"])) < 1e-8
    assert abs(u_f - float(fit_main["effective_offset_2026_obs"])) < 1e-9

    params = tte_sim.OdeParams(s=float(fit_main["s"]), tau=1.0, h=float(fit_main["h"]))
    sc = tte_sim.run_scenario(tasks_df, params)
    disp_fast = compute_displacement_at_years(r_vec, w_i, f_share, params.s, params.h)
    for yr in (2031.0, 2041.0):
        sn = sc["snapshots"][f"{int(yr)}"]
        assert abs(disp_fast[yr][0] - float(sn["tte_displaced_total_M"])) < 1e-9
        assert abs(disp_fast[yr][1] - float(sn["tte_displaced_female_M"])) < 1e-9


# ---------------------------------------------------------------------------
# Task 1: Pairs bootstrap over the 12 tasks
# ---------------------------------------------------------------------------


def run_pairs_bootstrap(
    tasks_df: pd.DataFrame,
    fit_main: dict[str, Any],
    baseline: dict[str, Any],
    out_dir: Path,
) -> dict[str, Any]:
    """Run B=1000 pairs bootstrap over the 12 tasks and produce CSV + figure."""
    r_orig = tasks_df["R_i"].to_numpy(dtype=float)
    a_orig = tasks_df["observed_adoption"].to_numpy(dtype=float)
    y_orig = logit(a_orig)
    w_i = tasks_df["workforce_share"].to_numpy(dtype=float) * tte_sim.WORKFORCE_TOTAL
    f_share = tasks_df["female_share"].to_numpy(dtype=float)
    n = len(r_orig)

    rng = np.random.default_rng(SEED_BOOTSTRAP)
    records: list[dict[str, float]] = []
    n_failed = 0

    for _ in range(B_TARGET):
        idx = rng.integers(0, n, size=n)
        ok, s_b, h_b, u_b, _ = fit_fl_tte_fast(r_orig[idx], y_orig[idx], tau_fixed=1.0)
        if not ok:
            n_failed += 1
            continue
        disp = compute_displacement_at_years(r_orig, w_i, f_share, s_b, h_b, years=(2031.0, 2041.0))
        records.append(
            {
                "s": s_b,
                "h_yr": h_b,
                "ell_drift_yr": 0.5 * h_b - 1.0,
                "effective_offset_2026_obs": u_b,
                "displaced_total_2031_M": disp[2031.0][0],
                "displaced_female_2031_M": disp[2031.0][1],
                "displaced_total_2041_M": disp[2041.0][0],
                "displaced_female_2041_M": disp[2041.0][1],
            }
        )

    boot_df = pd.DataFrame(records)
    b_valid = len(boot_df)
    point_estimates = {
        "s": float(fit_main["s"]),
        "h_yr": float(fit_main["h"]),
        "ell_drift_yr": 0.5 * float(fit_main["h"]) - 1.0,
        "effective_offset_2026_obs": float(fit_main["effective_offset_2026_obs"]),
        "displaced_total_2031_M": float(baseline["snapshots"]["2031"]["tte_displaced_total_M"]),
        "displaced_female_2031_M": float(baseline["snapshots"]["2031"]["tte_displaced_female_M"]),
        "displaced_total_2041_M": float(baseline["snapshots"]["2041"]["tte_displaced_total_M"]),
        "displaced_female_2041_M": float(baseline["snapshots"]["2041"]["tte_displaced_female_M"]),
    }

    summary_rows: list[dict[str, Any]] = []
    summary_dict: dict[str, dict[str, float]] = {}
    for col, pt in point_estimates.items():
        vals = boot_df[col].to_numpy(dtype=float)
        med = float(np.median(vals))
        mean_v = float(np.mean(vals))
        sd_v = float(np.std(vals, ddof=1))
        p2_5, p97_5 = [float(x) for x in np.percentile(vals, [2.5, 97.5])]
        row = {
            "quantity": col,
            "point_estimate": pt,
            "boot_median": med,
            "boot_mean": mean_v,
            "boot_sd": sd_v,
            "p2_5": p2_5,
            "p97_5": p97_5,
            "B_target": B_TARGET,
            "B_valid": b_valid,
            "B_failed": n_failed,
        }
        summary_rows.append(row)
        summary_dict[col] = {
            "point_estimate": pt,
            "median": med,
            "mean": mean_v,
            "sd": sd_v,
            "p2_5": p2_5,
            "p97_5": p97_5,
        }

    pd.DataFrame(summary_rows).to_csv(out_dir / "table_bootstrap.csv", index=False)

    # Plot fig_tte8_bootstrap.png (2 panels: h, effective_offset)
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.3))

    ax0 = axes[0]
    h_vals = boot_df["h_yr"].to_numpy(dtype=float)
    ax0.hist(h_vals, bins=28, range=(0.0, 7.0), color=tte_sim.OKABE_ITO[0], alpha=0.82, edgecolor="white", linewidth=0.6)
    ax0.axvline(point_estimates["h_yr"], color=tte_sim.OKABE_ITO[1], linestyle="--", linewidth=1.8, label=f"Main fit ($\\hat{{h}} = {point_estimates['h_yr']:.2f}$ yr)")
    ax0.axvline(summary_dict["h_yr"]["median"], color="#000000", linestyle=":", linewidth=1.6, label=f"Bootstrap median ({summary_dict['h_yr']['median']:.2f} yr)")
    ax0.set_xlabel("Planning horizon $h$ (yr)")
    ax0.set_ylabel("Bootstrap count")
    ax0.set_xlim(-0.15, 7.15)
    ax0.grid(True)
    ax0.legend(loc="upper center", frameon=True)

    ax1 = axes[1]
    off_vals = boot_df["effective_offset_2026_obs"].to_numpy(dtype=float)
    ax1.hist(off_vals, bins=28, color=tte_sim.OKABE_ITO[2], alpha=0.82, edgecolor="white", linewidth=0.6)
    ax1.axvline(tte_sim.PSI_2023, color=tte_sim.OKABE_ITO[1], linestyle="--", linewidth=1.9, label=f"Myopic / static $\\psi$ ({tte_sim.PSI_2023:.4f})")
    ax1.axvline(point_estimates["effective_offset_2026_obs"], color="#000000", linestyle="-.", linewidth=1.6, label=f"Main fit ({point_estimates['effective_offset_2026_obs']:.4f})")
    ax1.axvline(summary_dict["effective_offset_2026_obs"]["p2_5"], color="#555555", linestyle=":", linewidth=1.2, label=f"95% CI [{summary_dict['effective_offset_2026_obs']['p2_5']:.3f}, {summary_dict['effective_offset_2026_obs']['p97_5']:.3f}]")
    ax1.axvline(summary_dict["effective_offset_2026_obs"]["p97_5"], color="#555555", linestyle=":", linewidth=1.2)
    ax1.set_xlabel("Effective frontier offset at $t_{\\mathrm{obs}} = 2026.45$")
    ax1.set_ylabel("Bootstrap count")
    ax1.grid(True)
    ax1.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(out_dir / "fig_tte8_bootstrap.png")
    plt.close(fig)

    h_at_0 = int(np.sum(h_vals <= 1e-4))
    h_at_7 = int(np.sum(h_vals >= 7.0 - 1e-4))
    return {
        "seed": SEED_BOOTSTRAP,
        "B_target": B_TARGET,
        "B_valid": b_valid,
        "B_failed": n_failed,
        "h_at_lower_bound_count": h_at_0,
        "h_at_upper_bound_count": h_at_7,
        "frac_effective_offset_above_myopic_psi": float(np.mean(off_vals > tte_sim.PSI_2023)),
        "summary": summary_dict,
    }


# ---------------------------------------------------------------------------
# Tasks 2 & 4: Model comparison with LOO + LOO parameter sensitivity
# ---------------------------------------------------------------------------


def mansfield_parity_dates(r_vec: np.ndarray) -> np.ndarray:
    """Compute myopic SCS cost-parity date T_i = inf{t : psi(t) >= R_i}."""
    out = np.empty_like(r_vec, dtype=float)
    for idx, r_val in enumerate(r_vec):
        if r_val <= tte_sim.PSI_2013:
            out[idx] = tte_sim.T_START
        elif r_val <= tte_sim.PSI_2018:
            out[idx] = tte_sim.T_STEP_2018
        elif r_val <= tte_sim.PSI_2023:
            out[idx] = tte_sim.T_STEP_2023
        elif r_val <= tte_sim.PSI_2026:
            out[idx] = tte_sim.T_STEP_2026
        else:
            out[idx] = tte_sim.T_STEP_2026 + (r_val - tte_sim.PSI_2026) / tte_sim.DRIFT_G
    return out


def _ols_fit_predict(x_tr: np.ndarray, y_tr: np.ndarray, x_te: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Fit OLS on y_tr ~ x_tr and return (beta, x_te @ beta)."""
    beta, *_ = np.linalg.lstsq(x_tr, y_tr, rcond=None)
    return beta, x_te @ beta


def run_model_comparison_and_loo(
    tasks_df: pd.DataFrame,
    fit_main: dict[str, Any],
    fit_myopic: dict[str, Any],
    baseline: dict[str, Any],
    out_dir: Path,
) -> dict[str, Any]:
    """Run in-sample and LOO model comparison across models (a)-(e) and LOO param sensitivity."""
    r_vec = tasks_df["R_i"].to_numpy(dtype=float)
    a_obs = tasks_df["observed_adoption"].to_numpy(dtype=float)
    y_obs = logit(a_obs)
    xyz = tasks_df[["x", "y", "z"]].to_numpy(dtype=float)
    w_i = tasks_df["workforce_share"].to_numpy(dtype=float) * tte_sim.WORKFORCE_TOTAL
    f_share = tasks_df["female_share"].to_numpy(dtype=float)
    n = len(r_vec)

    t_parity = mansfield_parity_dates(r_vec)
    elapsed = tte_sim.T_OBS - t_parity

    x_c = np.column_stack([np.ones(n), -r_vec])
    x_d = np.column_stack([np.ones(n), elapsed])
    x_e = np.column_stack([np.ones(n), xyz])

    # In-sample fits
    y_in_a = np.asarray(fit_main["y_pred_logit"], dtype=float)
    y_in_b = np.asarray(fit_myopic["y_pred_logit"], dtype=float)
    beta_c, y_in_c = _ols_fit_predict(x_c, y_obs, x_c)
    beta_d, y_in_d = _ols_fit_predict(x_d, y_obs, x_d)
    beta_e, y_in_e = _ols_fit_predict(x_e, y_obs, x_e)

    # Verify (c) matches (a) in-sample
    c_s = 1.0 / float(beta_c[1])
    c_eff_offset = float(beta_c[0]) * c_s
    in_sample_max_diff_ac_logit = float(np.max(np.abs(y_in_c - y_in_a)))
    in_sample_diff_s_ac = abs(c_s - float(fit_main["s"]))
    in_sample_diff_off_ac = abs(c_eff_offset - float(fit_main["effective_offset_2026_obs"]))

    # LOO cross-validation
    loo_y: dict[str, np.ndarray] = {m: np.zeros(n, dtype=float) for m in ("a", "b", "c", "d", "e")}
    loo_fold_rows: list[dict[str, Any]] = []

    for i in range(n):
        mask = np.ones(n, dtype=bool)
        mask[i] = False

        # (a) FL-TTE (s, h)
        ok_a, sa, ha, ua, _ = fit_fl_tte_fast(r_vec[mask], y_obs[mask], tau_fixed=1.0)
        if not ok_a:
            raise RuntimeError(f"LOO fit failed for model (a) dropping task {i + 1}")
        y_pred_a_i = (ua - r_vec[i]) / sa
        loo_y["a"][i] = y_pred_a_i

        # Forward sim on ALL 12 tasks using LOO parameters (sa, ha)
        disp_loo = compute_displacement_at_years(r_vec, w_i, f_share, sa, ha, years=(2031.0, 2041.0))
        loo_fold_rows.append(
            {
                "row_type": "fold",
                "dropped_task_id": int(tasks_df["task_id"].iloc[i]),
                "dropped_task": str(tasks_df["name"].iloc[i]),
                "s": sa,
                "h_yr": ha,
                "ell_drift_yr": 0.5 * ha - 1.0,
                "effective_offset_2026_obs": ua,
                "displaced_total_2031_M": disp_loo[2031.0][0],
                "displaced_female_2031_M": disp_loo[2031.0][1],
                "displaced_total_2041_M": disp_loo[2041.0][0],
                "displaced_female_2041_M": disp_loo[2041.0][1],
                "heldout_A_obs": float(a_obs[i]),
                "heldout_A_pred_loo": float(expit(y_pred_a_i)),
            }
        )

        # (b) Myopic TTE (s; h=0)
        sb, ub, _ = fit_myopic_fast(r_vec[mask], y_obs[mask], tau_fixed=1.0)
        loo_y["b"][i] = (ub - r_vec[i]) / sb

        # (c) Static logit on R
        _, pred_c = _ols_fit_predict(x_c[mask], y_obs[mask], x_c[i : i + 1])
        loo_y["c"][i] = float(pred_c[0])

        # (d) Mansfield/Griliches logistic
        _, pred_d = _ols_fit_predict(x_d[mask], y_obs[mask], x_d[i : i + 1])
        loo_y["d"][i] = float(pred_d[0])

        # (e) Unconstrained (x, y, z)
        _, pred_e = _ols_fit_predict(x_e[mask], y_obs[mask], x_e[i : i + 1])
        loo_y["e"][i] = float(pred_e[0])

    # Assemble table_model_comparison.csv
    specs = [
        (
            "a",
            "FL-TTE main (s, h)",
            2,
            y_in_a,
            f"s={fit_main['s']:.4f}, h={fit_main['h']:.4f}",
        ),
        (
            "b",
            "Myopic TTE (s; h=0)",
            1,
            y_in_b,
            f"s={fit_myopic['s']:.4f}, h=0",
        ),
        (
            "c",
            "Static logit on R (a, s)",
            2,
            y_in_c,
            f"a={beta_c[0]:.4f}, s={c_s:.4f}",
        ),
        (
            "d",
            "Mansfield/Griliches (a, b)",
            2,
            y_in_d,
            f"a={beta_d[0]:.4f}, b={beta_d[1]:.4f}",
        ),
        (
            "e",
            "Unconstrained logit (x, y, z)",
            4,
            y_in_e,
            f"b=({beta_e[0]:.3f}, {beta_e[1]:.3f}, {beta_e[2]:.3f}, {beta_e[3]:.3f})",
        ),
    ]

    comp_rows: list[dict[str, Any]] = []
    for mid, mname, k_p, y_in, p_str in specs:
        in_m = tte_sim._eval_fit_metrics(a_obs, y_obs, y_in, k_params=k_p)
        y_l = loo_y[mid]
        a_l = expit(y_l)
        loo_rmse_a = float(np.sqrt(np.mean((a_obs - a_l) ** 2)))
        loo_rmse_logit = float(np.sqrt(np.mean((y_obs - y_l) ** 2)))
        loo_rho, loo_p = spearmanr(a_obs, a_l)
        comp_rows.append(
            {
                "model_id": mid,
                "model_name": mname,
                "k_params": k_p,
                "n_obs": n,
                "sse_logit": in_m["sse_logit"],
                "r2_logit": in_m["r2_logit"],
                "rmse_A": in_m["rmse_A"],
                "aic": in_m["aic"],
                "loo_rmse_A": loo_rmse_a,
                "loo_rmse_logit": loo_rmse_logit,
                "loo_spearman_rho": float(loo_rho),
                "loo_spearman_p": float(loo_p),
                "params_summary": p_str,
            }
        )

    comp_df = pd.DataFrame(comp_rows)
    comp_df.to_csv(out_dir / "table_model_comparison.csv", index=False)

    # Save table_loo_params.csv (full sample + 12 folds + min/max)
    folds_df = pd.DataFrame(loo_fold_rows)
    param_cols = [
        "s",
        "h_yr",
        "ell_drift_yr",
        "effective_offset_2026_obs",
        "displaced_total_2031_M",
        "displaced_female_2031_M",
        "displaced_total_2041_M",
        "displaced_female_2041_M",
    ]
    full_row = {
        "row_type": "full_sample",
        "dropped_task_id": "",
        "dropped_task": "All 12 tasks (main)",
        "s": float(fit_main["s"]),
        "h_yr": float(fit_main["h"]),
        "ell_drift_yr": 0.5 * float(fit_main["h"]) - 1.0,
        "effective_offset_2026_obs": float(fit_main["effective_offset_2026_obs"]),
        "displaced_total_2031_M": float(baseline["snapshots"]["2031"]["tte_displaced_total_M"]),
        "displaced_female_2031_M": float(baseline["snapshots"]["2031"]["tte_displaced_female_M"]),
        "displaced_total_2041_M": float(baseline["snapshots"]["2041"]["tte_displaced_total_M"]),
        "displaced_female_2041_M": float(baseline["snapshots"]["2041"]["tte_displaced_female_M"]),
        "heldout_A_obs": np.nan,
        "heldout_A_pred_loo": np.nan,
    }
    min_row: dict[str, Any] = {"row_type": "min", "dropped_task_id": "", "dropped_task": "LOO min", "heldout_A_obs": np.nan, "heldout_A_pred_loo": np.nan}
    max_row: dict[str, Any] = {"row_type": "max", "dropped_task_id": "", "dropped_task": "LOO max", "heldout_A_obs": np.nan, "heldout_A_pred_loo": np.nan}
    loo_ranges: dict[str, dict[str, float]] = {}
    for col in param_cols:
        mn = float(folds_df[col].min())
        mx = float(folds_df[col].max())
        min_row[col] = mn
        max_row[col] = mx
        loo_ranges[col] = {"full_sample": float(full_row[col]), "min": mn, "max": mx}

    loo_table_df = pd.concat([pd.DataFrame([full_row]), folds_df, pd.DataFrame([min_row, max_row])], ignore_index=True)
    loo_table_df.to_csv(out_dir / "table_loo_params.csv", index=False)

    # Plot fig_tte9_loo.png
    fig, ax = plt.subplots(figsize=(6.8, 5.8))
    ax.plot([0.0, 0.88], [0.0, 0.88], color="#666666", linestyle="--", linewidth=1.1, label="45° line", zorder=1)
    style_map = [
        ("a", "o", tte_sim.OKABE_ITO[0], 68, 1.0, "(a) FL-TTE main $(s, h)$", 0.85, 4),
        ("b", "s", tte_sim.OKABE_ITO[3], 48, 0.8, "(b) Myopic TTE $(s; h=0)$", 0.82, 3),
        ("c", "+", "#000000", 90, 1.5, "(c) Static logit on $R$ (matches a)", 0.95, 5),
        ("d", "^", tte_sim.OKABE_ITO[1], 56, 0.8, "(d) Mansfield/Griliches $(a, b)$", 0.85, 4),
        ("e", "D", tte_sim.OKABE_ITO[4], 44, 0.8, "(e) Unconstrained $(x, y, z)$", 0.82, 3),
    ]
    for mid, marker, color, size, lw, label, alpha, zord in style_map:
        a_pred_loo = expit(loo_y[mid])
        kwargs: dict[str, Any] = {"s": size, "marker": marker, "color": color, "alpha": alpha, "label": label, "zorder": zord}
        if marker in ("+", "x"):
            kwargs["linewidths"] = lw
        else:
            kwargs["edgecolors"] = "white"
            kwargs["linewidths"] = 0.6
        ax.scatter(a_obs, a_pred_loo, **kwargs)

    ax.set_xlabel("Observed task adoption share $A_{\\mathrm{obs}}$ (fraction)")
    ax.set_ylabel("Leave-one-out predicted share $\\hat{A}_{\\mathrm{LOO}}$ (fraction)")
    ax.set_xlim(-0.02, 0.86)
    ax.set_ylim(-0.02, 0.86)
    ax.grid(True)
    ax.legend(loc="upper left", frameon=True)
    fig.tight_layout()
    fig.savefig(out_dir / "fig_tte9_loo.png")
    plt.close(fig)

    return {
        "in_sample_match_a_vs_c": {
            "max_abs_diff_logit": in_sample_max_diff_ac_logit,
            "abs_diff_s": in_sample_diff_s_ac,
            "abs_diff_effective_offset": in_sample_diff_off_ac,
            "c_intercept_a": float(beta_c[0]),
            "c_scale_s": c_s,
            "c_effective_offset": c_eff_offset,
        },
        "mansfield_parity_dates": {
            str(tasks_df["name"].iloc[i]): float(t_parity[i]) for i in range(n)
        },
        "models": comp_df.to_dict(orient="records"),
        "loo_param_sensitivity": loo_ranges,
        "loo_folds": loo_fold_rows,
    }


# ---------------------------------------------------------------------------
# Task 3: Residuals of main model by production stage group
# ---------------------------------------------------------------------------


def run_stage_residuals(
    tasks_df: pd.DataFrame,
    fit_main: dict[str, Any],
    out_dir: Path,
) -> list[dict[str, Any]]:
    """Compute mean residuals on A and logit scales across production stage groups."""
    a_obs = tasks_df["observed_adoption"].to_numpy(dtype=float)
    y_obs = logit(a_obs)
    a_pred = np.asarray(fit_main["A_pred"], dtype=float)
    y_pred = np.asarray(fit_main["y_pred_logit"], dtype=float)
    task_ids = tasks_df["task_id"].astype(int).to_numpy()

    resid_a = a_obs - a_pred
    resid_y = y_obs - y_pred

    rows: list[dict[str, Any]] = []
    for grp_name, ids in STAGE_GROUPS:
        mask = np.isin(task_ids, ids)
        rows.append(
            {
                "stage_group": grp_name,
                "task_ids": ",".join(str(k) for k in ids),
                "count": int(np.sum(mask)),
                "mean_A_obs": float(np.mean(a_obs[mask])),
                "mean_A_pred": float(np.mean(a_pred[mask])),
                "mean_resid_A": float(np.mean(resid_a[mask])),
                "mean_resid_logit": float(np.mean(resid_y[mask])),
                "rmse_A": float(np.sqrt(np.mean(resid_a[mask] ** 2))),
                "rmse_logit": float(np.sqrt(np.mean(resid_y[mask] ** 2))),
            }
        )

    pd.DataFrame(rows).to_csv(out_dir / "table_residuals_stage.csv", index=False)
    return rows


# ---------------------------------------------------------------------------
# Task 5: Workforce-weight Dirichlet sensitivity
# ---------------------------------------------------------------------------


def run_workforce_weight_sensitivity(
    tasks_df: pd.DataFrame,
    fit_main: dict[str, Any],
    baseline: dict[str, Any],
    out_dir: Path,
) -> dict[str, Any]:
    """Dirichlet perturbation of the 12 workforce shares with main (s, h) fixed."""
    r_vec = tasks_df["R_i"].to_numpy(dtype=float)
    w_share = tasks_df["workforce_share"].to_numpy(dtype=float)
    f_share = tasks_df["female_share"].to_numpy(dtype=float)
    s_main = float(fit_main["s"])
    h_main = float(fit_main["h"])

    # Per-unit-workforce-share displacement multiplier at 2031 and 2041
    u_vals = eval_effective_offset_exact([tte_sim.T_OBS, 2031.0, 2041.0], h=h_main, tau=1.0)
    a_obs_m = expit((u_vals[0] - r_vec) / s_main)
    denom = np.maximum(1.0 - a_obs_m, 1e-12)
    mult_2031 = tte_sim.WORKFORCE_TOTAL * (expit((u_vals[1] - r_vec) / s_main) - a_obs_m) / denom / 1e6
    mult_2041 = tte_sim.WORKFORCE_TOTAL * (expit((u_vals[2] - r_vec) / s_main) - a_obs_m) / denom / 1e6

    alpha = DIRICHLET_K * w_share
    cvs_theoretical = np.sqrt((1.0 - w_share) / (w_share * (DIRICHLET_K + 1.0)))
    rng = np.random.default_rng(SEED_WEIGHTS)
    draws = rng.dirichlet(alpha, size=N_WEIGHT_DRAWS)  # shape (2000, 12)

    tot_2031 = draws @ mult_2031
    fem_2031 = draws @ (mult_2031 * f_share)
    fshare_2031 = fem_2031 / tot_2031

    tot_2041 = draws @ mult_2041
    fem_2041 = draws @ (mult_2041 * f_share)
    fshare_2041 = fem_2041 / tot_2041

    b31_tot = float(baseline["snapshots"]["2031"]["tte_displaced_total_M"])
    b31_fem = float(baseline["snapshots"]["2031"]["tte_displaced_female_M"])
    b41_tot = float(baseline["snapshots"]["2041"]["tte_displaced_total_M"])
    b41_fem = float(baseline["snapshots"]["2041"]["tte_displaced_female_M"])

    metrics = [
        ("displaced_total_2031_M", b31_tot, tot_2031),
        ("displaced_female_2031_M", b31_fem, fem_2031),
        ("female_share_displaced_2031", b31_fem / b31_tot, fshare_2031),
        ("displaced_total_2041_M", b41_tot, tot_2041),
        ("displaced_female_2041_M", b41_fem, fem_2041),
        ("female_share_displaced_2041", b41_fem / b41_tot, fshare_2041),
    ]

    rows: list[dict[str, Any]] = []
    summary_dict: dict[str, dict[str, float]] = {}
    for name, base_v, arr in metrics:
        p5, med, p95 = [float(x) for x in np.percentile(arr, [5.0, 50.0, 95.0])]
        mean_v = float(np.mean(arr))
        sd_v = float(np.std(arr, ddof=1))
        rows.append(
            {
                "metric": name,
                "baseline_value": base_v,
                "median": med,
                "mean": mean_v,
                "sd": sd_v,
                "p5": p5,
                "p95": p95,
                "dirichlet_K": DIRICHLET_K,
                "n_draws": N_WEIGHT_DRAWS,
            }
        )
        summary_dict[name] = {
            "baseline": base_v,
            "median": med,
            "mean": mean_v,
            "sd": sd_v,
            "p5": p5,
            "p95": p95,
        }

    pd.DataFrame(rows).to_csv(out_dir / "table_weights_sensitivity.csv", index=False)
    return {
        "seed": SEED_WEIGHTS,
        "n_draws": N_WEIGHT_DRAWS,
        "dirichlet_K": DIRICHLET_K,
        "share_cv_mean": float(np.mean(cvs_theoretical)),
        "share_cv_median": float(np.median(cvs_theoretical)),
        "share_cv_workforce_weighted": float(np.sum(w_share * cvs_theoretical)),
        "share_cv_min": float(np.min(cvs_theoretical)),
        "share_cv_max": float(np.max(cvs_theoretical)),
        "summary": summary_dict,
    }


# ---------------------------------------------------------------------------
# Task 6: Exact Free-Energy TTE vs Linear-Quadratic (LQ) TTE
# ---------------------------------------------------------------------------


def _solve_baseline_fe_or_lq(
    r_vec: np.ndarray,
    s: float,
    tau: float,
    h: float,
    zeta: float,
    fe: bool,
) -> tuple[np.ndarray, np.ndarray]:
    """Integrate 12-task 2nd-order uniform ODE (FE nonlinear or LQ linear) to 2041."""
    n = len(r_vec)
    mu = s * tau
    m = (mu ** 2) / (4.0 * (zeta ** 2) * s)
    psi_0 = float(tte_sim.psi_h_value(tte_sim.T_START, h=h))
    th_0 = (psi_0 - r_vec) / s
    y_curr = np.concatenate([th_0, np.zeros(n)])

    base_grid = np.linspace(tte_sim.T_START, tte_sim.T_END, int(round((tte_sim.T_END - tte_sim.T_START) / 0.02)) + 1)
    key_years = np.array([tte_sim.T_OBS, tte_sim.T_STEP_2026, tte_sim.T_POLICY, 2028.0, 2031.0, 2036.0, 2041.0])
    t_eval_arr = np.unique(np.concatenate([base_grid, key_years]))
    segments = tte_sim._regime_segments(tte_sim.T_START, tte_sim.T_END, h=h)

    all_t: list[np.ndarray] = []
    all_th: list[np.ndarray] = []
    for seg_idx, (t0, t1) in enumerate(segments):
        mask = (t_eval_arr >= t0) & (t_eval_arr <= t1) if seg_idx == 0 else (t_eval_arr > t0) & (t_eval_arr <= t1)
        seg_eval = t_eval_arr[mask]
        if seg_eval.size == 0:
            eval_arg: Any = [t1]
        elif abs(float(seg_eval[-1]) - t1) <= 1e-12:
            eval_arg = seg_eval
        else:
            eval_arg = np.append(seg_eval, t1)

        def rhs(t_val: float, y_val: np.ndarray) -> np.ndarray:
            th = y_val[:n]
            thd = y_val[n:]
            p_t = float(tte_sim.psi_h_value(t_val, h=h))
            th_star = (p_t - r_vec) / s
            nl = 0.5 * m * (1.0 - 2.0 * expit(th)) * (thd ** 2) if fe else 0.0
            thdd = (-nl - mu * thd - s * (th - th_star)) / m
            return np.concatenate([thd, thdd])

        sol = solve_ivp(
            rhs,
            (t0, t1),
            y_curr,
            method="LSODA",
            max_step=0.01,
            t_eval=eval_arg,
            rtol=1e-10,
            atol=1e-12,
        )
        if not sol.success:
            raise RuntimeError(f"FE/LQ ODE failed on [{t0}, {t1}]: {sol.message}")
        y_curr = sol.y[:, -1].copy()
        if seg_eval.size > 0:
            n_keep = len(seg_eval)
            all_t.append(sol.t[:n_keep])
            all_th.append(sol.y[:n, :n_keep])

    return np.concatenate(all_t), np.hstack(all_th)


def run_fe_vs_lq(
    tasks_df: pd.DataFrame,
    fit_main: dict[str, Any],
    out_dir: Path,
) -> list[dict[str, Any]]:
    """Compare Free-Energy (FE) vs Linear-Quadratic (LQ) uniform-mode ODEs."""
    r_vec = tasks_df["R_i"].to_numpy(dtype=float)
    w_i = tasks_df["workforce_share"].to_numpy(dtype=float) * tte_sim.WORKFORCE_TOTAL
    s_main = float(fit_main["s"])
    h_main = float(fit_main["h"])
    tau = 1.0
    mu = s_main * tau

    dpsi = tte_sim.PSI_2026 - tte_sim.PSI_2023  # +0.3075
    th_ss = dpsi / s_main
    a_init = 0.5
    a_ss = float(expit(th_ss))
    t_step_eval = np.linspace(0.0, 10.0 * tau, 1200)

    rows: list[dict[str, Any]] = []
    for zeta in (0.5, 1.0):
        m = (mu ** 2) / (4.0 * (zeta ** 2) * s_main)

        # Case 1: 12 tasks along baseline 2014->2041 psi_h path
        t_lq, th_lq = _solve_baseline_fe_or_lq(r_vec, s_main, tau, h_main, zeta, fe=False)
        t_fe, th_fe = _solve_baseline_fe_or_lq(r_vec, s_main, tau, h_main, zeta, fe=True)
        assert np.max(np.abs(t_lq - t_fe)) < 1e-12

        a_lq = expit(th_lq)
        a_fe = expit(th_fe)
        diff_a = np.abs(a_fe - a_lq)
        diff_th = np.abs(th_fe - th_lq)
        i_max, j_max = np.unravel_index(int(np.argmax(diff_a)), diff_a.shape)

        idx_obs = int(np.argmin(np.abs(t_lq - tte_sim.T_OBS)))
        idx_2041 = int(np.argmin(np.abs(t_lq - 2041.0)))
        dw_lq_2041 = float(np.sum(w_i * (a_lq[:, idx_2041] - a_lq[:, idx_obs]) / np.maximum(1.0 - a_lq[:, idx_obs], 1e-12)) / 1e6)
        dw_fe_2041 = float(np.sum(w_i * (a_fe[:, idx_2041] - a_fe[:, idx_obs]) / np.maximum(1.0 - a_fe[:, idx_obs], 1e-12)) / 1e6)

        rows.append(
            {
                "case": "baseline_12tasks_2014_2041",
                "zeta": zeta,
                "h_yr": h_main,
                "s": s_main,
                "tau": tau,
                "mu": mu,
                "m": m,
                "max_abs_diff_A": float(diff_a[i_max, j_max]),
                "max_abs_diff_theta": float(np.max(diff_th)),
                "location_of_max_diff_A": f"{tasks_df['name'].iloc[i_max]} @ t={t_lq[j_max]:.2f}",
                "overshoot_A_FE_pct": np.nan,
                "overshoot_A_LQ_pct": np.nan,
                "overshoot_theta_FE_pct": np.nan,
                "overshoot_theta_LQ_pct": np.nan,
                "displaced_2041_FE_M": dw_fe_2041,
                "displaced_2041_LQ_M": dw_lq_2041,
                "displaced_2041_abs_diff_M": abs(dw_fe_2041 - dw_lq_2041),
            }
        )

        # Case 2: Dec-2026 step response for frontier task (h = 0)
        sol_lq = solve_ivp(
            lambda _t, yv, mv=m: [yv[1], (-mu * yv[1] - s_main * (yv[0] - th_ss)) / mv],
            (0.0, 10.0 * tau),
            [0.0, 0.0],
            method="LSODA",
            max_step=tau / 250.0,
            t_eval=t_step_eval,
            rtol=1e-10,
            atol=1e-12,
        )
        sol_fe = solve_ivp(
            lambda _t, yv, mv=m: [
                yv[1],
                (-0.5 * mv * (1.0 - 2.0 * expit(yv[0])) * (yv[1] ** 2) - mu * yv[1] - s_main * (yv[0] - th_ss)) / mv,
            ],
            (0.0, 10.0 * tau),
            [0.0, 0.0],
            method="LSODA",
            max_step=tau / 250.0,
            t_eval=t_step_eval,
            rtol=1e-10,
            atol=1e-12,
        )
        if not sol_lq.success or not sol_fe.success:
            raise RuntimeError(f"Step FE/LQ ODE failed for zeta={zeta}")

        th_s_lq = sol_lq.y[0]
        th_s_fe = sol_fe.y[0]
        a_s_lq = expit(th_s_lq)
        a_s_fe = expit(th_s_fe)
        diff_step_a = np.abs(a_s_fe - a_s_lq)
        k_max = int(np.argmax(diff_step_a))

        os_a_lq = max(0.0, 100.0 * (float(np.max(a_s_lq)) - a_ss) / (a_ss - a_init))
        os_a_fe = max(0.0, 100.0 * (float(np.max(a_s_fe)) - a_ss) / (a_ss - a_init))
        os_th_lq = max(0.0, 100.0 * (float(np.max(th_s_lq)) - th_ss) / th_ss)
        os_th_fe = max(0.0, 100.0 * (float(np.max(th_s_fe)) - th_ss) / th_ss)

        rows.append(
            {
                "case": "step_frontier_dec2026",
                "zeta": zeta,
                "h_yr": 0.0,
                "s": s_main,
                "tau": tau,
                "mu": mu,
                "m": m,
                "max_abs_diff_A": float(diff_step_a[k_max]),
                "max_abs_diff_theta": float(np.max(np.abs(th_s_fe - th_s_lq))),
                "location_of_max_diff_A": f"t_rel={t_step_eval[k_max]:.2f} yr",
                "overshoot_A_FE_pct": os_a_fe,
                "overshoot_A_LQ_pct": os_a_lq,
                "overshoot_theta_FE_pct": os_th_fe,
                "overshoot_theta_LQ_pct": os_th_lq,
                "displaced_2041_FE_M": np.nan,
                "displaced_2041_LQ_M": np.nan,
                "displaced_2041_abs_diff_M": np.nan,
            }
        )

    pd.DataFrame(rows).to_csv(out_dir / "table_fe_vs_lq.csv", index=False)
    return rows


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------


def main() -> None:
    """Execute all robustness checks and write CSVs, figures, and JSON summary."""
    t_start = time.perf_counter()
    tte_sim.configure_matplotlib()

    repo_root = SCRIPT_DIR.parent
    tasks_csv = repo_root / "src" / "scs" / "data" / "tasks.csv"
    out_dir = SCRIPT_DIR / "out"
    out_dir.mkdir(parents=True, exist_ok=True)

    tasks_df = tte_sim.load_tasks(tasks_csv)
    calib = tte_sim.calibrate_model(tasks_df)
    fit_main = calib["main"]
    fit_myopic = calib["myopic"]
    main_params = tte_sim.OdeParams(s=float(fit_main["s"]), tau=float(fit_main["tau"]), h=float(fit_main["h"]))
    baseline = tte_sim.run_scenario(tasks_df, main_params)

    verify_fast_equivalence(tasks_df, fit_main)

    # 1. Pairs bootstrap
    boot_res = run_pairs_bootstrap(tasks_df, fit_main, baseline, out_dir)
    # 2 & 4. Model comparison + LOO param sensitivity
    comp_res = run_model_comparison_and_loo(tasks_df, fit_main, fit_myopic, baseline, out_dir)
    # 3. Stage residuals
    stage_res = run_stage_residuals(tasks_df, fit_main, out_dir)
    # 5. Workforce-weight sensitivity
    weights_res = run_workforce_weight_sensitivity(tasks_df, fit_main, baseline, out_dir)
    # 6. Free-energy vs LQ
    fe_lq_res = run_fe_vs_lq(tasks_df, fit_main, out_dir)

    elapsed_s = time.perf_counter() - t_start

    # 7. Consolidated JSON
    results_rob = {
        "runtime_seconds": elapsed_s,
        "bootstrap": boot_res,
        "model_comparison": comp_res,
        "stage_residuals": stage_res,
        "workforce_weight_sensitivity": weights_res,
        "fe_vs_lq": fe_lq_res,
    }
    with (out_dir / "results_robustness.json").open("w", encoding="utf-8") as fh:
        json.dump(tte_sim._json_safe(results_rob), fh, indent=2)

    # Print concise summary
    print(f"TTE robustness completed in {elapsed_s:.2f}s. Outputs written to: {out_dir}")
    print(
        f"\n[1] Pairs Bootstrap (B_target={boot_res['B_target']}, valid={boot_res['B_valid']}, "
        f"failed={boot_res['B_failed']}, h@0={boot_res['h_at_lower_bound_count']}, h@7={boot_res['h_at_upper_bound_count']}):"
    )
    for key, label in [
        ("s", "s"),
        ("h_yr", "h (yr)"),
        ("ell_drift_yr", "ell (yr)"),
        ("effective_offset_2026_obs", "eff_offset"),
        ("displaced_total_2031_M", "disp_tot_2031 (M)"),
        ("displaced_female_2031_M", "disp_fem_2031 (M)"),
        ("displaced_total_2041_M", "disp_tot_2041 (M)"),
        ("displaced_female_2041_M", "disp_fem_2041 (M)"),
    ]:
        st = boot_res["summary"][key]
        print(f"  {label:18s}: pt={st['point_estimate']:+.4f} | med={st['median']:+.4f} [{st['p2_5']:+.4f}, {st['p97_5']:+.4f}]")

    print("\n[2] Model Comparison & LOO:")
    for m in comp_res["models"]:
        print(
            f"  ({m['model_id']}) {m['model_name']:30s} k={m['k_params']} | "
            f"SSE={m['sse_logit']:.4f} R2={m['r2_logit']:.4f} RMSE_A={m['rmse_A']:.4f} AIC={m['aic']:.2f} | "
            f"LOO: RMSE_A={m['loo_rmse_A']:.4f} RMSE_logit={m['loo_rmse_logit']:.4f} rho={m['loo_spearman_rho']:.4f}"
        )
    ac = comp_res["in_sample_match_a_vs_c"]
    print(f"  Verify (c)==(a) in-sample: max|d_logit|={ac['max_abs_diff_logit']:.2e}, |ds|={ac['abs_diff_s']:.2e}, |doff|={ac['abs_diff_effective_offset']:.2e}")

    print("\n[3] Residuals by Stage Group:")
    for sr in stage_res:
        print(f"  {sr['stage_group']:18s} (n={sr['count']}): mean_resid_A={sr['mean_resid_A']:+.4f}, mean_resid_logit={sr['mean_resid_logit']:+.4f}")

    print("\n[4] LOO Parameter & 2041 Displacement Ranges (Model a):")
    for col in ("s", "h_yr", "effective_offset_2026_obs", "displaced_total_2041_M", "displaced_female_2041_M"):
        rg = comp_res["loo_param_sensitivity"][col]
        print(f"  {col:26s}: [{rg['min']:+.4f}, {rg['max']:+.4f}] (full={rg['full_sample']:+.4f})")

    print(
        f"\n[5] Workforce-Weight Sensitivity (Dirichlet K={weights_res['dirichlet_K']:.0f}, "
        f"draws={weights_res['n_draws']}, median CV={weights_res['share_cv_median']:.3f}, mean CV={weights_res['share_cv_mean']:.3f}):"
    )
    for k, v in weights_res["summary"].items():
        print(f"  {k:28s}: base={v['baseline']:.4f} | med={v['median']:.4f} [p5={v['p5']:.4f}, p95={v['p95']:.4f}]")

    print("\n[6] Free-Energy vs Linear-Quadratic TTE:")
    for fr in fe_lq_res:
        os_str = (
            f" | overshoot A: FE={fr['overshoot_A_FE_pct']:.2f}% vs LQ={fr['overshoot_A_LQ_pct']:.2f}%"
            if not math.isnan(fr["overshoot_A_FE_pct"])
            else ""
        )
        print(f"  {fr['case']:27s} zeta={fr['zeta']:.1f}: max|A_FE-A_LQ|={fr['max_abs_diff_A']:.6f}{os_str}")


if __name__ == "__main__":
    main()
