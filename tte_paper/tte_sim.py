"""TTE (Task-Transition Economics) dynamic generalisation of SCS.

Implements Section 5(a)-(f) of ``tte_paper/MODEL_SPEC.md`` with a
forward-looking planning horizon ``h`` (average log cost advantage over
``[t, t + h]``):
  (a) Per-task uniform-mode ODE with piecewise wage-step and linear-drift
      target ``psi_h(t) = (1/h) * int_t^{t+h} psi(u) du``.
  (b) Nonlinear least-squares calibration on logit(A_obs) at t_obs = 2026.45
      fixing tau = 1.0 yr (overdamped, m = 0) and fitting (s, h), plus the
      myopic baseline (h = 0), tau sensitivity ({0.5, 1.0, 2.0}), and
      damping-ratio sensitivity (zeta in {0.5, 1.0, 2.0} at main (s, h)).
  (c) Forward baseline simulation to 2041.0, crossing years, displacement,
      economic health index H, and comparison with static SCS and myopic TTE.
  (d) Firm-size strata (small, large) and 2027+ policy counterfactuals.
  (e) Dec-2026 step-response overshoot comparison across zeta in {0.5, 1, 2, inf}
      at main s, tau = 1.0 yr, and h = 0.
  (f) 2-D damped Klein-Gordon PDE wave propagation on (x2, x3) in [0, 10]^2
      at main s, tau = 1.0 yr, zeta = 0.7, c = 1.0.

Outputs CSV tables, 200-dpi academic PNG figures (serif font, colour-blind-safe
palette, no in-figure titles), and ``results.json`` into ``tte_paper/out/``.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.special import expit, logit
from scipy.stats import spearmanr

# ---------------------------------------------------------------------------
# Authoritative constants from tte_paper/MODEL_SPEC.md and SCS benchmark
# ---------------------------------------------------------------------------

NORMAL_VECTOR = np.array([-0.1395, 0.1768, 0.1176], dtype=float)

T_START = 2014.0
T_STEP_2018 = 2018.92
T_STEP_2023 = 2023.92
T_OBS = 2026.45
T_STEP_2026 = 2026.92
T_POLICY = 2027.00
T_END = 2041.0

PSI_2013 = -1.2625
PSI_2018 = -0.8507
PSI_2023 = -0.4044
PSI_2026 = -0.0969
DRIFT_G = 0.074

WORKFORCE_TOTAL = 4.20e6
STRATA_SHIFTS: dict[str, float] = {
    "medium_baseline": 0.0,
    "small_stratum": -0.2342,
    "large_stratum": 0.2054,
}
POLICY_DELTAS: dict[str, float] = {
    "duty_tti_exemption": 0.1075,
    "grid_bess": 0.0248,
    "automation_surcharge": -0.0593,
    "combined_exemption_bess": 0.1075 + 0.0248,
}

# Okabe-Ito colour-blind-safe palette + extended dark accents for 12-task curves
OKABE_ITO = [
    "#0072B2",  # blue
    "#D55E00",  # vermilion
    "#009E73",  # bluish green
    "#E69F00",  # orange
    "#CC79A7",  # reddish purple
    "#56B4E9",  # sky blue
    "#000000",  # black
    "#882255",  # wine
]

TASK_PALETTE_12 = [
    "#0072B2",
    "#D55E00",
    "#009E73",
    "#CC79A7",
    "#E69F00",
    "#56B4E9",
    "#332288",
    "#882255",
    "#117733",
    "#88CCEE",
    "#AA4499",
    "#44AA99",
]

SHORT_TASK_NAMES: dict[int, str] = {
    1: "1. CAD Marker",
    2: "2. Auto Spreading",
    3: "3. Comp. Knitting",
    4: "4. Buttonholing",
    5: "5. CNC Cutting",
    6: "6. RFID Packing",
    7: "7. Pocket Welting",
    8: "8. Trim & Press",
    9: "9. Laser Washing",
    10: "10. AI Vision QC",
    11: "11. 3D Sewing",
    12: "12. Custom Draping",
}


@dataclass(frozen=True)
class OdeParams:
    """Parameterisation of the TTE uniform-mode ODE in (s, tau, h, zeta)."""

    s: float
    tau: float
    h: float = 0.0
    zeta: float = math.inf

    @property
    def mu(self) -> float:
        """Adjustment friction mu = tau * s."""
        return self.tau * self.s

    @property
    def m(self) -> float:
        """Inertial mass m = mu^2 / (4 * zeta^2 * s); 0 when zeta == inf."""
        if math.isinf(self.zeta):
            return 0.0
        return (self.mu ** 2) / (4.0 * (self.zeta ** 2) * self.s)


def configure_matplotlib() -> None:
    """Configure global Matplotlib styles for 200-dpi academic serif figures."""
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["DejaVu Serif", "Times New Roman", "Georgia"],
            "mathtext.fontset": "dejavuserif",
            "font.size": 10,
            "axes.labelsize": 11,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "legend.fontsize": 8.5,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.8,
            "grid.linestyle": "--",
            "grid.alpha": 0.28,
            "figure.dpi": 200,
            "savefig.dpi": 200,
            "savefig.bbox": "tight",
        }
    )


def load_tasks(csv_path: Path) -> pd.DataFrame:
    """Load the 12-task RMG dataset and compute automation index R_i = n . (x, y, z)."""
    df = pd.read_csv(csv_path)
    coords = df[["x", "y", "z"]].to_numpy(dtype=float)
    df["R_i"] = coords @ NORMAL_VECTOR
    df["short_name"] = df["task_id"].astype(int).map(SHORT_TASK_NAMES)
    return df


def psi_value(
    t: float | np.ndarray,
    stratum_shift: float = 0.0,
    policy_delta: float = 0.0,
    policy_start: float = T_POLICY,
) -> float | np.ndarray:
    """Evaluate piecewise frontier offset psi(t) with optional stratum/policy shifts."""
    t_arr = np.asarray(t, dtype=float)
    base = np.where(
        t_arr < T_STEP_2018,
        PSI_2013,
        np.where(
            t_arr < T_STEP_2023,
            PSI_2018,
            np.where(
                t_arr < T_STEP_2026,
                PSI_2023,
                PSI_2026 + DRIFT_G * (t_arr - T_STEP_2026),
            ),
        ),
    )
    pol = np.where(t_arr >= policy_start, policy_delta, 0.0)
    out = base + stratum_shift + pol
    return float(out) if np.ndim(t) == 0 else out


_F_AT_2023 = PSI_2018 * (T_STEP_2023 - T_STEP_2018)
_F_AT_2026 = _F_AT_2023 + PSI_2023 * (T_STEP_2026 - T_STEP_2023)


def _psi_base_antideriv(x: np.ndarray) -> np.ndarray:
    """Continuous antiderivative of base medium-stratum psi(u) (drift extends beyond 2041)."""
    return np.where(
        x < T_STEP_2018,
        PSI_2013 * (x - T_STEP_2018),
        np.where(
            x < T_STEP_2023,
            PSI_2018 * (x - T_STEP_2018),
            np.where(
                x < T_STEP_2026,
                _F_AT_2023 + PSI_2023 * (x - T_STEP_2023),
                _F_AT_2026
                + PSI_2026 * (x - T_STEP_2026)
                + 0.5 * DRIFT_G * (x - T_STEP_2026) ** 2,
            ),
        ),
    )


def psi_h_value(
    t: float | np.ndarray,
    h: float = 0.0,
    stratum_shift: float = 0.0,
    policy_delta: float = 0.0,
    policy_start: float = T_POLICY,
) -> float | np.ndarray:
    """Exact analytical forward-looking average offset psi_h(t) = (1/h) * int_t^{t+h} psi(u) du."""
    if h <= 1e-12:
        return psi_value(
            t,
            stratum_shift=stratum_shift,
            policy_delta=policy_delta,
            policy_start=policy_start,
        )
    t_arr = np.asarray(t, dtype=float)
    base_diff = _psi_base_antideriv(t_arr + h) - _psi_base_antideriv(t_arr)
    if abs(policy_delta) > 0.0:
        pol_diff = policy_delta * (
            np.maximum(0.0, t_arr + h - policy_start) - np.maximum(0.0, t_arr - policy_start)
        )
    else:
        pol_diff = 0.0
    out = (base_diff + pol_diff) / h + stratum_shift
    return float(out) if np.ndim(t) == 0 else out


def _regime_segments(
    t_start: float,
    t_end: float,
    h: float = 0.0,
    policy_delta: float = 0.0,
    policy_start: float = T_POLICY,
) -> list[tuple[float, float]]:
    """Split [t_start, t_end] at discontinuities of psi(t) and kinks of psi_h(t)."""
    breaks = [T_STEP_2018, T_STEP_2023, T_STEP_2026]
    if abs(policy_delta) > 0.0:
        breaks.append(policy_start)
    if h > 1e-12:
        breaks = breaks + [b - h for b in breaks]
    inner = sorted(b for b in breaks if t_start + 1e-10 < b < t_end - 1e-10)
    pts = [t_start]
    for b in inner:
        if b - pts[-1] > 1e-10 and t_end - b > 1e-10:
            pts.append(b)
    pts.append(t_end)
    return [(pts[k], pts[k + 1]) for k in range(len(pts) - 1) if pts[k + 1] > pts[k]]


def solve_tasks_ode(
    r_vec: np.ndarray,
    params: OdeParams,
    t_end: float = T_END,
    t_eval: np.ndarray | None = None,
    stratum_shift: float = 0.0,
    policy_delta: float = 0.0,
    policy_start: float = T_POLICY,
    method: str = "LSODA",
    max_step: float = 0.01,
) -> tuple[np.ndarray, np.ndarray]:
    """Integrate the per-task uniform-mode ODE from equilibrium at t=2014.0 to t_end.

    Returns ``(times, theta)`` where ``theta`` has shape ``(n_tasks, len(times))``.
    """
    r_arr = np.asarray(r_vec, dtype=float)
    n_tasks = len(r_arr)
    psi_0 = float(
        psi_h_value(
            T_START,
            h=params.h,
            stratum_shift=stratum_shift,
            policy_delta=policy_delta,
            policy_start=policy_start,
        )
    )
    theta_0 = (psi_0 - r_arr) / params.s

    is_overdamped = math.isinf(params.zeta)
    y_curr = theta_0.copy() if is_overdamped else np.concatenate([theta_0, np.zeros(n_tasks)])
    m_val = params.m
    mu_val = params.mu
    has_horizon = params.h > 1e-12

    segments = _regime_segments(
        T_START,
        t_end,
        h=params.h,
        policy_delta=policy_delta,
        policy_start=policy_start,
    )
    t_eval_arr = np.asarray(t_eval, dtype=float) if t_eval is not None else None

    all_t: list[np.ndarray] = []
    all_th: list[np.ndarray] = []

    for seg_idx, (seg_t0, seg_t1) in enumerate(segments):
        seg_eval: np.ndarray | None = None
        if t_eval_arr is not None:
            if seg_idx == 0:
                mask = (t_eval_arr >= seg_t0) & (t_eval_arr <= seg_t1)
            else:
                mask = (t_eval_arr > seg_t0) & (t_eval_arr <= seg_t1)
            seg_eval = t_eval_arr[mask]

        # Ensure solver still runs cleanly even if seg_eval happens to be empty
        if seg_eval is not None and seg_eval.size == 0:
            eval_arg = [seg_t1]
        elif seg_eval is not None:
            # Always include seg_t1 to chain state continuously into next segment
            eval_arg = (
                seg_eval
                if abs(float(seg_eval[-1]) - seg_t1) <= 1e-12
                else np.append(seg_eval, seg_t1)
            )
        else:
            eval_arg = None

        # When h == 0, lock the interior piecewise regime on [seg_t0, seg_t1] to avoid jump ambiguity.
        # When h > 0, psi_h is continuous everywhere and evaluated directly.
        seg_psi_const: float | None = None
        pol_active = 0.0
        if not has_horizon:
            seg_mid = 0.5 * (seg_t0 + seg_t1)
            pol_active = policy_delta if seg_mid >= policy_start else 0.0
            if seg_mid < T_STEP_2026:
                seg_psi_const = float(
                    psi_value(
                        seg_mid,
                        stratum_shift=stratum_shift,
                        policy_delta=policy_delta,
                        policy_start=policy_start,
                    )
                )

        if is_overdamped:
            def rhs_1st(
                t_val: float,
                y_val: np.ndarray,
                psi_c: float | None = seg_psi_const,
                p_act: float = pol_active,
            ) -> np.ndarray:
                if has_horizon:
                    p_t = float(
                        psi_h_value(
                            t_val,
                            h=params.h,
                            stratum_shift=stratum_shift,
                            policy_delta=policy_delta,
                            policy_start=policy_start,
                        )
                    )
                elif psi_c is not None:
                    p_t = psi_c
                else:
                    p_t = PSI_2026 + DRIFT_G * (t_val - T_STEP_2026) + stratum_shift + p_act
                th_star = (p_t - r_arr) / params.s
                return -(y_val - th_star) / params.tau

            sol = solve_ivp(
                rhs_1st,
                (seg_t0, seg_t1),
                y_curr,
                method=method,
                max_step=max_step,
                t_eval=eval_arg,
                rtol=1e-10,
                atol=1e-12,
            )
        else:
            def rhs_2nd(
                t_val: float,
                y_val: np.ndarray,
                psi_c: float | None = seg_psi_const,
                p_act: float = pol_active,
            ) -> np.ndarray:
                th = y_val[:n_tasks]
                thd = y_val[n_tasks:]
                if has_horizon:
                    p_t = float(
                        psi_h_value(
                            t_val,
                            h=params.h,
                            stratum_shift=stratum_shift,
                            policy_delta=policy_delta,
                            policy_start=policy_start,
                        )
                    )
                elif psi_c is not None:
                    p_t = psi_c
                else:
                    p_t = PSI_2026 + DRIFT_G * (t_val - T_STEP_2026) + stratum_shift + p_act
                th_star = (p_t - r_arr) / params.s
                thdd = (-mu_val * thd - params.s * (th - th_star)) / m_val
                return np.concatenate([thd, thdd])

            sol = solve_ivp(
                rhs_2nd,
                (seg_t0, seg_t1),
                y_curr,
                method=method,
                max_step=max_step,
                t_eval=eval_arg,
                rtol=1e-10,
                atol=1e-12,
            )

        if not sol.success:
            raise RuntimeError(f"ODE integration failed on [{seg_t0}, {seg_t1}]: {sol.message}")

        y_curr = sol.y[:, -1].copy()

        if t_eval_arr is None:
            if seg_idx == 0:
                all_t.append(sol.t)
                all_th.append(sol.y[:n_tasks])
            else:
                all_t.append(sol.t[1:])
                all_th.append(sol.y[:n_tasks, 1:])
        elif seg_eval is not None and seg_eval.size > 0:
            n_keep = len(seg_eval)
            all_t.append(sol.t[:n_keep])
            all_th.append(sol.y[:n_tasks, :n_keep])

    return np.concatenate(all_t), np.hstack(all_th)


# ---------------------------------------------------------------------------
# Section (b): Calibration & Jacobian / sensitivity diagnostics
# ---------------------------------------------------------------------------


def _eval_fit_metrics(
    a_obs: np.ndarray,
    y_obs: np.ndarray,
    y_mod: np.ndarray,
    k_params: int | None,
) -> dict[str, Any]:
    """Compute SSE, R^2 (logit scale), RMSE (A scale), Spearman rho, and AIC."""
    a_mod = expit(y_mod)
    resid = y_obs - y_mod
    sse = float(np.sum(resid ** 2))
    tss = float(np.sum((y_obs - np.mean(y_obs)) ** 2))
    r2_logit = 1.0 - sse / tss
    rmse_a = float(np.sqrt(np.mean((a_obs - a_mod) ** 2)))
    rho, pval = spearmanr(a_obs, a_mod)
    n_obs = len(a_obs)
    aic = float(n_obs * math.log(sse / n_obs) + 2.0 * k_params) if k_params is not None else None
    return {
        "n": n_obs,
        "k": k_params if k_params is not None else 0,
        "sse_logit": sse,
        "r2_logit": float(r2_logit),
        "rmse_A": rmse_a,
        "spearman_rho": float(rho),
        "spearman_p": float(pval),
        "aic": aic,
    }


def _fit_overdamped_sh(
    r_vec: np.ndarray,
    a_obs: np.ndarray,
    y_obs: np.ndarray,
    tau_fixed: float,
    model_name: str,
    spec_group: str,
) -> dict[str, Any]:
    """Fit (s, h) by nonlinear least squares on logit residuals at fixed tau (m=0)."""
    n_obs = len(a_obs)

    def resid_fn(p: np.ndarray) -> np.ndarray:
        _, th = solve_tasks_ode(
            r_vec,
            OdeParams(s=float(p[0]), tau=tau_fixed, h=float(p[1]), zeta=math.inf),
            t_end=T_OBS,
            t_eval=np.array([T_OBS]),
        )
        return y_obs - th[:, -1]

    best_res = None
    for x0 in ([0.55, 3.5], [0.55, 1.0], [0.55, 6.0], [0.80, 2.5], [0.35, 4.5]):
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
        if best_res is None or cand.cost < best_res.cost:
            best_res = cand

    assert best_res is not None
    s_hat = float(best_res.x[0])
    h_hat = float(best_res.x[1])
    params = OdeParams(s=s_hat, tau=tau_fixed, h=h_hat, zeta=math.inf)
    _, th_fit = solve_tasks_ode(r_vec, params, t_end=T_OBS, t_eval=np.array([T_OBS]))
    y_pred = th_fit[:, -1]
    metrics = _eval_fit_metrics(a_obs, y_obs, y_pred, k_params=2)

    offset_vec = s_hat * y_pred + r_vec
    offset_spread = float(np.ptp(offset_vec))
    if offset_spread > 1e-10:
        raise RuntimeError(f"Expected spatially uniform offset_t, got spread {offset_spread}")
    eff_offset = float(np.mean(offset_vec))

    jac = best_res.jac
    dof = n_obs - 2
    sigma2 = metrics["sse_logit"] / dof
    h_at_bound = h_hat <= 1e-4 or h_hat >= 7.0 - 1e-4
    s_at_bound = s_hat <= 0.05 + 1e-4 or s_hat >= 5.0 - 1e-4
    j_s_norm = float(np.linalg.norm(jac[:, 0]))
    j_h_norm = float(np.linalg.norm(jac[:, 1]))
    se_s: float | None = None
    se_h: float | None = None
    if not s_at_bound and not h_at_bound and j_s_norm > 1e-8 and j_h_norm > 1e-8:
        cov = sigma2 * np.linalg.pinv(jac.T @ jac)
        se_s = float(math.sqrt(max(0.0, float(cov[0, 0]))))
        se_h = float(math.sqrt(max(0.0, float(cov[1, 1]))))
    elif not s_at_bound and j_s_norm > 1e-8:
        se_s = float(math.sqrt(sigma2 / (j_s_norm ** 2)))

    note = "interior optimum" if (not h_at_bound and not s_at_bound) else "boundary optimum"
    return {
        "spec_group": spec_group,
        "model": model_name,
        "zeta": "inf",
        "tau": tau_fixed,
        "s": s_hat,
        "se_s": se_s,
        "h": h_hat,
        "se_h": se_h,
        "mu": params.mu,
        "m": params.m,
        **metrics,
        "effective_offset_2026_obs": eff_offset,
        "note": note,
        "y_pred_logit": y_pred,
        "A_pred": expit(y_pred),
    }


def _fit_myopic_s(
    r_vec: np.ndarray,
    a_obs: np.ndarray,
    y_obs: np.ndarray,
    tau_fixed: float = 1.0,
) -> dict[str, Any]:
    """Fit myopic (h=0) overdamped model in s only at fixed tau=1.0 yr."""
    n_obs = len(a_obs)

    def resid_fn(p: np.ndarray) -> np.ndarray:
        _, th = solve_tasks_ode(
            r_vec,
            OdeParams(s=float(p[0]), tau=tau_fixed, h=0.0, zeta=math.inf),
            t_end=T_OBS,
            t_eval=np.array([T_OBS]),
        )
        return y_obs - th[:, -1]

    best_res = None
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
        if best_res is None or cand.cost < best_res.cost:
            best_res = cand

    assert best_res is not None
    s_hat = float(best_res.x[0])
    params = OdeParams(s=s_hat, tau=tau_fixed, h=0.0, zeta=math.inf)
    _, th_fit = solve_tasks_ode(r_vec, params, t_end=T_OBS, t_eval=np.array([T_OBS]))
    y_pred = th_fit[:, -1]
    metrics = _eval_fit_metrics(a_obs, y_obs, y_pred, k_params=1)

    offset_vec = s_hat * y_pred + r_vec
    eff_offset = float(np.mean(offset_vec))

    dof = n_obs - 1
    sigma2 = metrics["sse_logit"] / dof
    j_norm = float(np.linalg.norm(best_res.jac[:, 0]))
    se_s = float(math.sqrt(sigma2 / (j_norm ** 2))) if j_norm > 1e-8 else None

    return {
        "spec_group": "myopic",
        "model": "myopic_h0_tau_1.0",
        "zeta": "inf",
        "tau": tau_fixed,
        "s": s_hat,
        "se_s": se_s,
        "h": 0.0,
        "se_h": None,
        "mu": params.mu,
        "m": params.m,
        **metrics,
        "effective_offset_2026_obs": eff_offset,
        "note": "myopic benchmark (h=0 fixed, tau=1.0 fixed)",
        "y_pred_logit": y_pred,
        "A_pred": expit(y_pred),
    }


def calibrate_model(tasks_df: pd.DataFrame) -> dict[str, Any]:
    """Calibrate main (s, h) at tau=1.0, myopic h=0, tau sensitivity, and zeta sensitivity."""
    r_vec = tasks_df["R_i"].to_numpy(dtype=float)
    a_obs = tasks_df["observed_adoption"].to_numpy(dtype=float)
    y_obs = logit(a_obs)

    # Main specification: tau = 1.0 fixed, overdamped (m = 0), fit (s, h)
    fit_main = _fit_overdamped_sh(
        r_vec,
        a_obs,
        y_obs,
        tau_fixed=1.0,
        model_name="main_overdamped_tau_1.0",
        spec_group="main",
    )

    # (i) Myopic model h = 0 fitting s only at tau = 1.0
    fit_myopic = _fit_myopic_s(r_vec, a_obs, y_obs, tau_fixed=1.0)

    # (ii) Sensitivity over tau in {0.5, 1.0, 2.0}, refitting (s, h) each
    tau_sens: dict[str, dict[str, Any]] = {}
    for tau_val in (0.5, 1.0, 2.0):
        tau_key = f"{tau_val:.1f}"
        if abs(tau_val - 1.0) < 1e-12:
            entry = dict(fit_main)
            entry["spec_group"] = "tau_sensitivity"
            entry["model"] = f"sensitivity_tau_{tau_key}"
            tau_sens[tau_key] = entry
        else:
            tau_sens[tau_key] = _fit_overdamped_sh(
                r_vec,
                a_obs,
                y_obs,
                tau_fixed=tau_val,
                model_name=f"sensitivity_tau_{tau_key}",
                spec_group="tau_sensitivity",
            )

    # (iii) Sensitivity over zeta in {0.5, 1.0, 2.0} at tau=1.0 and main (s, h)
    zeta_sens: dict[str, dict[str, Any]] = {}
    s_main = float(fit_main["s"])
    h_main = float(fit_main["h"])
    for z_val in (0.5, 1.0, 2.0):
        pz = OdeParams(s=s_main, tau=1.0, h=h_main, zeta=z_val)
        _, th_z = solve_tasks_ode(r_vec, pz, t_end=T_OBS, t_eval=np.array([T_OBS]))
        y_z = th_z[:, -1]
        mz = _eval_fit_metrics(a_obs, y_obs, y_z, k_params=None)
        eff_z = float(np.mean(s_main * y_z + r_vec))
        z_key = f"{z_val:.1f}"
        zeta_sens[z_key] = {
            "spec_group": "zeta_sensitivity",
            "model": f"sensitivity_zeta_{z_key}",
            "zeta": z_val,
            "tau": 1.0,
            "s": s_main,
            "se_s": None,
            "h": h_main,
            "se_h": None,
            "mu": pz.mu,
            "m": pz.m,
            **mz,
            "effective_offset_2026_obs": eff_z,
            "note": "evaluated at main (s, h) with tau=1.0 (no refit)",
        }

    return {
        "main": fit_main,
        "myopic": fit_myopic,
        "tau_sensitivity": tau_sens,
        "zeta_sensitivity": zeta_sens,
    }


# ---------------------------------------------------------------------------
# Sections (c) & (d): Forward simulation, crossing years, displacement, policy
# ---------------------------------------------------------------------------


def _crossing_year_for_task(
    times: np.ndarray,
    a_path: np.ndarray,
    a_at_obs: float,
) -> tuple[str, float | None]:
    """Determine first year A_i(t) reaches 0.5, formatted per spec."""
    if a_at_obs >= 0.5:
        return "<=2026", None
    idx = np.where(a_path >= 0.5)[0]
    if idx.size == 0:
        return ">2041", None
    k = int(idx[0])
    if k == 0:
        return "<=2026", float(times[0])
    a0, a1 = float(a_path[k - 1]), float(a_path[k])
    t0, t1 = float(times[k - 1]), float(times[k])
    frac = (0.5 - a0) / (a1 - a0) if a1 > a0 else 0.0
    t_cross = t0 + frac * (t1 - t0)
    return f"{t_cross:.2f}", float(t_cross)


def run_scenario(
    tasks_df: pd.DataFrame,
    params: OdeParams,
    stratum_shift: float = 0.0,
    policy_delta: float = 0.0,
) -> dict[str, Any]:
    """Run 2014->2041 ODE for one stratum/policy scenario and summarise metrics."""
    r_vec = tasks_df["R_i"].to_numpy(dtype=float)
    w_i = tasks_df["workforce_share"].to_numpy(dtype=float) * WORKFORCE_TOTAL
    w_share = tasks_df["workforce_share"].to_numpy(dtype=float)
    f_share = tasks_df["female_share"].to_numpy(dtype=float)

    base_grid = np.linspace(T_START, T_END, int(round((T_END - T_START) / 0.02)) + 1)
    key_years = np.array([T_OBS, T_STEP_2026, T_POLICY, 2028.0, 2031.0, 2036.0, 2041.0])
    t_eval = np.unique(np.concatenate([base_grid, key_years]))

    times, theta = solve_tasks_ode(
        r_vec,
        params,
        t_end=T_END,
        t_eval=t_eval,
        stratum_shift=stratum_shift,
        policy_delta=policy_delta,
        policy_start=T_POLICY,
    )
    a_mat = expit(theta)

    # Verify spatial uniformity of psi-equivalent realised front offset_t = s*theta_i(t) + R_i
    offset_mat = params.s * theta + r_vec[:, None]
    offset_spread = float(np.max(np.ptp(offset_mat, axis=0)))
    if offset_spread > 1e-10:
        raise RuntimeError(f"Expected uniform offset_t across tasks, got spread {offset_spread}")
    offset_t = offset_mat[0, :]

    idx_obs = int(np.argmin(np.abs(times - T_OBS)))
    a_obs_model = a_mat[:, idx_obs]

    # Displaced workers from manual pool W_i at t >= t_obs
    denom = np.maximum(1.0 - a_obs_model[:, None], 1e-12)
    dw_mat = w_i[:, None] * (a_mat - a_obs_model[:, None]) / denom
    dw_total = np.sum(dw_mat, axis=0)
    dw_female = np.sum(dw_mat * f_share[:, None], axis=0)

    # Economic health H_i(t) = A_i(t) * (1 - exp(-Delta_i(t)))
    psi_t = np.asarray(
        psi_value(times, stratum_shift=stratum_shift, policy_delta=policy_delta, policy_start=T_POLICY),
        dtype=float,
    )
    delta_mat = psi_t[None, :] - r_vec[:, None]
    h_mat = a_mat * (1.0 - np.exp(-delta_mat))
    sector_h = np.sum(w_share[:, None] * h_mat, axis=0)

    # Static SCS benchmark on the same timeline
    scs_mask = r_vec[:, None] < psi_t[None, :]
    scs_total = np.sum(w_i[:, None] * scs_mask, axis=0)
    scs_female = np.sum((w_i * f_share)[:, None] * scs_mask, axis=0)
    scs_n_tasks = np.sum(scs_mask, axis=0)

    cross_labels: list[str] = []
    cross_nums: list[float | None] = []
    for i in range(len(r_vec)):
        lbl, num = _crossing_year_for_task(times, a_mat[i], float(a_obs_model[i]))
        cross_labels.append(lbl)
        cross_nums.append(num)

    snapshots: dict[str, dict[str, float | int]] = {}
    for yr in (T_OBS, T_STEP_2026, T_POLICY, 2028.0, 2031.0, 2036.0, 2041.0):
        k = int(np.argmin(np.abs(times - yr)))
        if yr in (T_OBS, T_STEP_2026):
            yr_key = f"{yr:.2f}"
        else:
            yr_key = f"{int(yr)}"
        # At T_STEP_2026 exact step instant, report post-step SCS psi=-0.0969 alongside pre-step A,
        # while T_POLICY (2027.0) shows post-step settled TTE displacement under Dec-2026 regime.
        snapshots[yr_key] = {
            "year": float(times[k]),
            "psi": float(psi_t[k]),
            "tte_displaced_total_M": float(dw_total[k] / 1e6),
            "tte_displaced_female_M": float(dw_female[k] / 1e6),
            "tte_sector_H": float(sector_h[k]),
            "scs_static_exposed_total_M": float(scs_total[k] / 1e6),
            "scs_static_exposed_female_M": float(scs_female[k] / 1e6),
            "scs_static_tasks_exposed": int(scs_n_tasks[k]),
        }

    return {
        "times": times,
        "psi_t": psi_t,
        "theta_mat": theta,
        "offset_t": offset_t,
        "offset_spread": offset_spread,
        "A_mat": a_mat,
        "H_mat": h_mat,
        "dw_total": dw_total,
        "dw_female": dw_female,
        "sector_H": sector_h,
        "scs_total": scs_total,
        "scs_female": scs_female,
        "crossing_labels": cross_labels,
        "crossing_numeric": cross_nums,
        "snapshots": snapshots,
    }


# ---------------------------------------------------------------------------
# Section (e): Dec-2026 step-response illustration
# ---------------------------------------------------------------------------


def simulate_step_response(s: float, tau: float) -> tuple[pd.DataFrame, dict[str, np.ndarray]]:
    """Simulate step response to Dec-2026 +0.3075 jump for zeta in {0.5, 1, 2, inf}."""
    dpsi = PSI_2026 - PSI_2023  # +0.3075
    th_ss = dpsi / s
    a_init = 0.5
    a_ss = float(expit(th_ss))

    t_max = 10.0 * tau
    t_eval = np.linspace(0.0, t_max, 1200)
    rows: list[dict[str, Any]] = []
    curves: dict[str, np.ndarray] = {"t_rel": t_eval, "t_norm": t_eval / tau}

    for zeta in (0.5, 1.0, 2.0, math.inf):
        if math.isinf(zeta):
            sol = solve_ivp(
                lambda _t, y: -(y - th_ss) / tau,
                (0.0, t_max),
                [0.0],
                method="LSODA",
                max_step=tau / 250.0,
                t_eval=t_eval,
                rtol=1e-10,
                atol=1e-12,
            )
            th = sol.y[0]
            mu_val = tau * s
            m_val = 0.0
            z_label = "inf"
        else:
            mu_val = tau * s
            m_val = (mu_val ** 2) / (4.0 * (zeta ** 2) * s)
            sol = solve_ivp(
                lambda _t, y, mv=m_val, muv=mu_val: [
                    y[1],
                    (-muv * y[1] - s * (y[0] - th_ss)) / mv,
                ],
                (0.0, t_max),
                [0.0, 0.0],
                method="LSODA",
                max_step=tau / 250.0,
                t_eval=t_eval,
                rtol=1e-10,
                atol=1e-12,
            )
            th = sol.y[0]
            z_label = f"{zeta:.1f}"

        a_curve = expit(th)
        curves[z_label] = a_curve

        idx_peak = int(np.argmax(th))
        th_peak = float(th[idx_peak])
        a_peak = float(a_curve[idx_peak])
        os_th = max(0.0, 100.0 * (th_peak - th_ss) / th_ss)
        os_a = max(0.0, 100.0 * (a_peak - a_ss) / (a_ss - a_init))
        peak_time = float(t_eval[idx_peak]) if os_th > 1e-6 else float("nan")

        # 2% settling time on theta relative to step size
        err = np.abs(th - th_ss) / th_ss
        unsettled = np.where(err > 0.02)[0]
        settle_t = float(t_eval[min(len(t_eval) - 1, int(unsettled[-1]) + 1)]) if unsettled.size else 0.0

        rows.append(
            {
                "zeta": z_label,
                "s": s,
                "tau": tau,
                "mu": mu_val,
                "m": m_val,
                "A_initial": a_init,
                "A_steady": a_ss,
                "A_peak": a_peak,
                "theta_initial": 0.0,
                "theta_steady": th_ss,
                "theta_peak": th_peak,
                "overshoot_A_pct": os_a,
                "overshoot_theta_pct": os_th,
                "peak_time_yr": peak_time,
                "settling_time_2pct_yr": settle_t,
            }
        )

    return pd.DataFrame(rows), curves


# ---------------------------------------------------------------------------
# Section (f): 2-D PDE shock-wave propagation
# ---------------------------------------------------------------------------


def _laplacian_neumann(u: np.ndarray, dx: float) -> np.ndarray:
    """5-point Laplacian with mirror-ghost Neumann BC (d_n phi = 0)."""
    pad = np.pad(u, 1, mode="reflect")
    return (pad[2:, 1:-1] + pad[:-2, 1:-1] + pad[1:-1, 2:] + pad[1:-1, :-2] - 4.0 * u) / (
        dx ** 2
    )


def solve_pde_2d(
    tasks_df: pd.DataFrame,
    s: float,
    tau: float = 1.0,
    zeta: float = 0.7,
    c_target: float = 1.0,
    t_end: float = 8.0,
    n_grid: int = 101,
    snapshot_times: tuple[float, ...] = (0.5, 1.0, 2.0, 4.0),
) -> dict[str, Any]:
    """Solve m*phi_tt + mu*phi_t - D*lap(phi) + s*phi = s*B(x2,x3)*1[t>=0] on [0,10]^2."""
    mu = tau * s
    m = (mu ** 2) / (4.0 * (zeta ** 2) * s)
    d_diff = (c_target ** 2) * m
    gamma = mu / m
    omega_n = math.sqrt(s / m)

    x_axis = np.linspace(0.0, 10.0, n_grid)
    dx = float(x_axis[1] - x_axis[0])
    x2_grid, x3_grid = np.meshgrid(x_axis, x_axis, indexing="ij")
    bump = np.exp(-(((x2_grid - 6.4) ** 2 + (x3_grid - 5.4) ** 2) / (2.0 * 1.0 ** 2)))

    # CFL-safe time step respecting both wave propagation and local oscillator frequency
    dt_cfl = 0.35 * dx / (math.sqrt(2.0) * c_target)
    dt_osc = 0.10 / omega_n
    dt_damp = 0.25 / gamma
    dt = min(dt_cfl, dt_osc, dt_damp)
    n_steps = int(math.ceil(t_end / dt))
    dt = t_end / n_steps

    phi = np.zeros((n_grid, n_grid), dtype=float)
    vel = np.zeros((n_grid, n_grid), dtype=float)

    # First pass / store trajectory at moderate cadence for arrival maps
    snap_dict: dict[float, np.ndarray] = {}
    snap_indices = {int(round(st / dt)): st for st in snapshot_times}

    # Store history snapshots to compute arrival time once steady response is known
    sample_stride = max(1, n_steps // 400)
    history_t: list[float] = []
    history_phi: list[np.ndarray] = []

    inv_denom = 1.0 / (1.0 + 0.5 * dt * gamma)
    for step in range(1, n_steps + 1):
        t_now = step * dt
        f_curr = (c_target ** 2) * _laplacian_neumann(phi, dx) - (s / m) * (phi - bump)
        v_half = vel + 0.5 * dt * (f_curr - gamma * vel)
        phi = phi + dt * v_half
        f_next = (c_target ** 2) * _laplacian_neumann(phi, dx) - (s / m) * (phi - bump)
        vel = (v_half + 0.5 * dt * f_next) * inv_denom

        if step in snap_indices:
            snap_dict[snap_indices[step]] = phi.copy()
        if step % sample_stride == 0 or step == n_steps:
            history_t.append(t_now)
            history_phi.append(phi.copy())

    phi_steady = phi.copy()
    steady_max = float(np.max(phi_steady))
    thresh_01 = 0.1 * steady_max

    t_arr_01 = np.full((n_grid, n_grid), np.nan, dtype=float)
    t_arr_05_local = np.full((n_grid, n_grid), np.nan, dtype=float)
    t_arr_lead = np.full((n_grid, n_grid), np.nan, dtype=float)

    local_half_target = 0.5 * phi_steady
    lead_thresh = 1e-3

    for t_val, p_val in zip(history_t, history_phi):
        m1 = (p_val >= thresh_01) & np.isnan(t_arr_01)
        t_arr_01[m1] = t_val
        m2 = (p_val >= local_half_target) & np.isnan(t_arr_05_local)
        t_arr_05_local[m2] = t_val
        m3 = (p_val >= lead_thresh) & np.isnan(t_arr_lead)
        t_arr_lead[m3] = t_val

    # Measure front speed along negative x2 ray (i=64 down to 0, j=54)
    ray_r = np.arange(65) * dx
    ray_01 = t_arr_01[64::-1, 54]
    ray_05 = t_arr_05_local[64::-1, 54]
    ray_lead = t_arr_lead[64::-1, 54]

    def _fit_speed(t_ray: np.ndarray, r_min: float, r_max: float) -> float | None:
        valid = (~np.isnan(t_ray)) & (ray_r >= r_min) & (ray_r <= r_max)
        if int(np.sum(valid)) < 4:
            return None
        slope, _ = np.polyfit(ray_r[valid], t_ray[valid], 1)
        return float(1.0 / slope) if slope > 1e-9 else None

    speed_05_local = _fit_speed(ray_05, 2.0, 5.5)
    speed_lead = _fit_speed(ray_lead, 2.0, 5.5)
    speed_01_smax = _fit_speed(ray_01, 1.5, 4.0)

    # Extract arrival times at the 12 task projections (y, z)
    task_rows: list[dict[str, Any]] = []
    for _, row in tasks_df.iterrows():
        iy = int(round(float(row["y"]) / dx))
        iz = int(round(float(row["z"]) / dx))
        dist = float(math.hypot(float(row["y"]) - 6.4, float(row["z"]) - 5.4))
        ta_01 = float(t_arr_01[iy, iz]) if not np.isnan(t_arr_01[iy, iz]) else float("nan")
        ta_05 = (
            float(t_arr_05_local[iy, iz]) if not np.isnan(t_arr_05_local[iy, iz]) else float("nan")
        )
        task_rows.append(
            {
                "task_id": int(row["task_id"]),
                "task": str(row["name"]),
                "stage": str(row["stage"]),
                "y": float(row["y"]),
                "z": float(row["z"]),
                "dist_from_shock": dist,
                "arrival_time_0p1_smax_yr": ta_01,
                "arrival_time_0p5_local_yr": ta_05,
                "phi_steady": float(phi_steady[iy, iz]),
                "tau_yr": tau,
            }
        )

    return {
        "x_axis": x_axis,
        "dx": dx,
        "dt": dt,
        "n_steps": n_steps,
        "mu": mu,
        "m": m,
        "D": d_diff,
        "lambda_screen": math.sqrt(d_diff / s),
        "damping_rate": mu / (2.0 * m),
        "snapshots": snap_dict,
        "phi_steady": phi_steady,
        "steady_max": steady_max,
        "arrival_threshold_0p1_smax": thresh_01,
        "t_arrival_01": t_arr_01,
        "reached_fraction_0p1_smax": float(np.mean(~np.isnan(t_arr_01))),
        "speed_0p5_local": speed_05_local,
        "speed_leading_1e3": speed_lead,
        "speed_0p1_smax": speed_01_smax,
        "arrival_df": pd.DataFrame(task_rows),
    }


# ---------------------------------------------------------------------------
# Plotting helpers (no titles inside figures, serif, colour-blind-safe, 200 dpi)
# ---------------------------------------------------------------------------


def plot_fig1_fit(out_path: Path, tasks_df: pd.DataFrame, fit_main: dict[str, Any]) -> None:
    """Figure 1: Observed vs fitted mid-2026 adoption across all 12 tasks."""
    a_obs = tasks_df["observed_adoption"].to_numpy(dtype=float)
    a_pred = np.asarray(fit_main["A_pred"], dtype=float)

    fig, ax = plt.subplots(figsize=(6.4, 5.6))
    ax.plot([0.0, 0.90], [0.0, 0.90], color="#666666", linestyle="--", linewidth=1.1, label="45° line")
    ax.scatter(
        a_obs,
        a_pred,
        s=65,
        color=OKABE_ITO[0],
        edgecolors="black",
        linewidths=0.6,
        zorder=4,
    )

    # Hand-tuned offsets (dx, dy) in data coords to avoid collisions among the 12 labels
    offsets: dict[int, tuple[float, float, str]] = {
        1: (-0.015, -0.042, "center"),
        2: (0.018, -0.028, "left"),
        3: (-0.020, 0.032, "right"),
        4: (0.015, 0.028, "left"),
        5: (0.020, -0.012, "left"),
        6: (0.018, 0.025, "left"),
        7: (0.020, -0.045, "left"),
        8: (-0.018, -0.036, "right"),
        9: (0.018, 0.022, "left"),
        10: (0.018, -0.010, "left"),
        11: (0.020, 0.022, "left"),
        12: (0.020, -0.012, "left"),
    }
    for i, row in tasks_df.iterrows():
        tid = int(row["task_id"])
        dx_o, dy_o, ha = offsets[tid]
        ax.annotate(
            str(row["short_name"]),
            xy=(a_obs[i], a_pred[i]),
            xytext=(a_obs[i] + dx_o, a_pred[i] + dy_o),
            fontsize=8.0,
            ha=ha,
            va="center",
            arrowprops={"arrowstyle": "-", "color": "#888888", "lw": 0.6},
        )

    info = (
        f"$\\hat{{s}} = {fit_main['s']:.3f}$ (SE {fit_main['se_s']:.3f})\n"
        f"$\\hat{{h}} = {fit_main['h']:.2f}$ yr (SE {fit_main['se_h']:.2f})\n"
        f"$\\tau = {fit_main['tau']:.2f}$ yr (fixed, $m=0$)\n"
        f"$R^2_{{\\mathrm{{logit}}}} = {fit_main['r2_logit']:.3f}$\n"
        f"$\\mathrm{{RMSE}}_A = {fit_main['rmse_A']:.3f}$\n"
        f"Spearman $\\rho = {fit_main['spearman_rho']:.3f}$"
    )
    ax.text(
        0.04,
        0.95,
        info,
        transform=ax.transAxes,
        va="top",
        ha="left",
        fontsize=8.8,
        bbox={"boxstyle": "round,pad=0.35", "facecolor": "#f7f7f7", "edgecolor": "#bbbbbb"},
    )

    ax.set_xlabel("Observed task adoption share $A_{\\mathrm{obs}}$ (fraction)")
    ax.set_ylabel("Fitted TTE adoption share $A_{\\mathrm{model}}(2026.45)$ (fraction)")
    ax.set_xlim(-0.02, 0.88)
    ax.set_ylim(-0.02, 0.88)
    ax.grid(True)
    ax.legend(loc="lower right", frameon=True)
    fig.savefig(out_path)
    plt.close(fig)


def plot_fig2_paths(out_path: Path, tasks_df: pd.DataFrame, baseline: dict[str, Any]) -> None:
    """Figure 2: Dynamic adoption paths A_i(t) from 2014 to 2041 for all 12 tasks."""
    times = baseline["times"]
    a_mat = baseline["A_mat"]

    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    linestyles = ["-", "--", "-.", ":"]
    for i, row in tasks_df.iterrows():
        ax.plot(
            times,
            a_mat[i],
            color=TASK_PALETTE_12[i % len(TASK_PALETTE_12)],
            linestyle=linestyles[i // 6 if i < 12 else 0],
            linewidth=1.6,
            label=str(row["short_name"]),
        )

    for step_t, lbl in [
        (T_STEP_2018, "2018 wage step"),
        (T_STEP_2023, "2023 wage step"),
        (T_STEP_2026, "Dec-2026 step"),
    ]:
        ax.axvline(step_t, color="#555555", linestyle="--", linewidth=0.9, alpha=0.75)
        ax.text(step_t + 0.15, 0.96, lbl, rotation=90, va="top", ha="left", fontsize=7.8, color="#444444")

    ax.axvline(T_OBS, color=OKABE_ITO[1], linestyle=":", linewidth=1.1)
    ax.axhline(0.5, color="#888888", linestyle=":", linewidth=0.9)

    ax.set_xlabel("Year")
    ax.set_ylabel("Task automation share $A_i(t)$ (fraction)")
    ax.set_xlim(2014.0, 2041.0)
    ax.set_ylim(0.0, 1.0)
    ax.grid(True)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, ncol=1)
    fig.savefig(out_path)
    plt.close(fig)


def plot_fig3_displacement(out_path: Path, baseline: dict[str, Any]) -> None:
    """Figure 3: TTE dynamic displaced workers vs SCS static exposure (2026.45-2041)."""
    times = baseline["times"]
    mask = times >= T_OBS - 1e-9
    t_sub = times[mask]
    dw_tot = baseline["dw_total"][mask] / 1e6
    dw_fem = baseline["dw_female"][mask] / 1e6
    scs_tot = baseline["scs_total"][mask] / 1e6
    scs_fem = baseline["scs_female"][mask] / 1e6

    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    ax.plot(t_sub, dw_tot, color=OKABE_ITO[0], linewidth=2.2, label="TTE dynamic displaced (total)")
    ax.plot(t_sub, dw_fem, color=OKABE_ITO[2], linewidth=2.2, label="TTE dynamic displaced (female)")
    ax.step(
        t_sub,
        scs_tot,
        where="post",
        color=OKABE_ITO[1],
        linestyle="--",
        linewidth=1.8,
        label="SCS static step exposure (total)",
    )
    ax.step(
        t_sub,
        scs_fem,
        where="post",
        color=OKABE_ITO[4],
        linestyle="--",
        linewidth=1.8,
        label="SCS static step exposure (female)",
    )

    ax.set_xlabel("Year")
    ax.set_ylabel("Workers (millions)")
    ax.set_xlim(T_OBS, 2041.0)
    ax.set_ylim(0.0, 3.35)
    ax.grid(True)
    ax.legend(loc="upper left", frameon=True)
    fig.savefig(out_path)
    plt.close(fig)


def plot_fig4_step(out_path: Path, step_df: pd.DataFrame, curves: dict[str, np.ndarray]) -> None:
    """Figure 4: Frontier task step response after Dec-2026 (+0.3075) across zeta."""
    t_rel = curves["t_rel"]
    tau_val = float(step_df["tau"].iloc[0])
    a_ss = float(step_df["A_steady"].iloc[0])

    fig, ax = plt.subplots(figsize=(6.8, 4.6))
    styles = [
        ("0.5", OKABE_ITO[1], "-", "$\\zeta = 0.5$ (underdamped)"),
        ("1.0", OKABE_ITO[0], "--", "$\\zeta = 1.0$ (critical)"),
        ("2.0", OKABE_ITO[2], "-.", "$\\zeta = 2.0$ (overdamped 2nd-order)"),
        ("inf", OKABE_ITO[6], ":", "$\\zeta = \\infty$ (1st-order $m=0$)"),
    ]
    for z_key, col, ls, lbl in styles:
        ax.plot(t_rel, curves[z_key], color=col, linestyle=ls, linewidth=2.0, label=lbl)

    ax.axhline(a_ss, color="#777777", linestyle="--", linewidth=0.9, label=f"Steady state $A^* = {a_ss:.3f}$")
    row_05 = step_df[step_df["zeta"] == "0.5"].iloc[0]
    ax.annotate(
        f"Peak overshoot: {row_05['overshoot_A_pct']:.1f}% ($A$)\n({row_05['overshoot_theta_pct']:.1f}% in $\\theta$)",
        xy=(float(row_05["peak_time_yr"]), float(row_05["A_peak"])),
        xytext=(float(row_05["peak_time_yr"]) + 1.8 * tau_val, float(row_05["A_peak"]) + 0.004),
        fontsize=8.5,
        va="center",
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "alpha": 0.9, "edgecolor": "#dddddd"},
        arrowprops={"arrowstyle": "->", "color": OKABE_ITO[1], "lw": 1.0},
    )

    ax.set_xlabel("Time since Dec-2026 step (yr)")
    ax.set_ylabel("Task automation share $A(t)$ (fraction)")
    ax.set_xlim(0.0, float(t_rel[-1]))
    ymax = max(0.68, float(step_df["A_peak"].max()) + 0.025)
    ax.set_ylim(0.49, ymax)
    ax.grid(True)

    secax = ax.secondary_xaxis("top", functions=(lambda x: x / tau_val, lambda x: x * tau_val))
    secax.set_xlabel("Dimensionless time ($t / \\tau$)")
    ax.legend(loc="lower right", frameon=True)
    fig.savefig(out_path)
    plt.close(fig)


def plot_fig5_wave(out_path: Path, pde_res: dict[str, Any]) -> None:
    """Figure 5: 2-D PDE shock-wave snapshots at t = 0.5, 1.0, 2.0, 4.0 yr."""
    snap_times = sorted(pde_res["snapshots"].keys())
    vmax = max(float(np.max(pde_res["snapshots"][t])) for t in snap_times)

    fig, axes = plt.subplots(2, 2, figsize=(8.2, 7.0), sharex=True, sharey=True)
    im = None
    for ax, st in zip(axes.ravel(), snap_times):
        field = pde_res["snapshots"][st]
        im = ax.imshow(
            field.T,
            origin="lower",
            extent=[0.0, 10.0, 0.0, 10.0],
            cmap="cividis",
            vmin=0.0,
            vmax=vmax,
            aspect="equal",
        )
        ax.scatter([6.4], [5.4], marker="*", s=70, color="#D55E00", edgecolors="white", linewidths=0.5)
        ax.text(
            0.04,
            0.93,
            f"$t = {st:.1f}$ yr",
            transform=ax.transAxes,
            color="white",
            fontsize=9.5,
            fontweight="bold",
            va="top",
            bbox={"boxstyle": "round,pad=0.2", "facecolor": "black", "alpha": 0.45, "edgecolor": "none"},
        )
        ax.spines["top"].set_visible(True)
        ax.spines["right"].set_visible(True)

    for ax in axes[1, :]:
        ax.set_xlabel("Task complexity $x_2$ (task units)")
    for ax in axes[:, 0]:
        ax.set_ylabel("Skill requirement $x_3$ (task units)")

    fig.subplots_adjust(right=0.86, wspace=0.08, hspace=0.10)
    cbar_ax = fig.add_axes([0.89, 0.14, 0.025, 0.72])
    assert im is not None
    cbar = fig.colorbar(im, cax=cbar_ax)
    cbar.set_label("Logit shock wave $\\phi(x_2, x_3, t)$ (log-odds)")
    fig.savefig(out_path)
    plt.close(fig)


def plot_fig6_arrival(out_path: Path, pde_res: dict[str, Any]) -> None:
    """Figure 6: Arrival-time map (phi >= 0.1*max steady) with projected task markers."""
    t_arr = pde_res["t_arrival_01"]
    x_axis = pde_res["x_axis"]
    arr_df = pde_res["arrival_df"]

    fig, ax = plt.subplots(figsize=(6.8, 5.8))
    cmap = plt.get_cmap("cividis").copy()
    cmap.set_bad("#eeeeee")
    im = ax.imshow(
        np.ma.masked_invalid(t_arr).T,
        origin="lower",
        extent=[0.0, 10.0, 0.0, 10.0],
        cmap=cmap,
        vmin=0.0,
        vmax=8.0,
        aspect="equal",
    )

    x2g, x3g = np.meshgrid(x_axis, x_axis, indexing="ij")
    t_min = float(np.nanmin(t_arr))
    t_max = float(np.nanmax(t_arr))
    valid_levels = [lv for lv in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0) if t_min < lv < t_max]
    if valid_levels:
        cs = ax.contour(x2g, x3g, t_arr, levels=valid_levels, colors="white", linewidths=0.8, alpha=0.85)
        if len(cs.levels) > 0:
            ax.clabel(cs, fmt="%d yr", fontsize=7.5, colors="white")

    ax.scatter(
        arr_df["y"],
        arr_df["z"],
        s=55,
        color="#D55E00",
        edgecolors="white",
        linewidths=0.8,
        zorder=5,
    )
    ax.scatter([6.4], [5.4], marker="*", s=130, color="#F0E442", edgecolors="black", linewidths=0.7, zorder=6)

    label_offsets: dict[int, tuple[float, float, str]] = {
        1: (-0.18, 0.24, "right"),
        2: (-0.18, -0.22, "right"),
        3: (-0.22, -0.10, "right"),
        4: (0.18, 0.24, "left"),
        5: (-0.08, 0.36, "right"),
        6: (0.18, -0.24, "left"),
        7: (0.20, -0.18, "left"),
        8: (0.18, -0.22, "left"),
        9: (-0.18, 0.22, "right"),
        10: (0.20, 0.24, "left"),
        11: (0.18, 0.20, "left"),
        12: (-0.18, -0.24, "right"),
    }
    for _, row in arr_df.iterrows():
        tid = int(row["task_id"])
        dx_l, dy_l, ha = label_offsets[tid]
        ta = row["arrival_time_0p1_smax_yr"]
        txt = f"{tid} ({ta:.1f}y)" if not math.isnan(ta) else f"{tid} (>8y)"
        ax.annotate(
            txt,
            xy=(float(row["y"]), float(row["z"])),
            xytext=(float(row["y"]) + dx_l, float(row["z"]) + dy_l),
            fontsize=7.6,
            color="black",
            ha=ha,
            va="center",
            bbox={"boxstyle": "round,pad=0.14", "facecolor": "white", "alpha": 0.78, "edgecolor": "none"},
            zorder=7,
        )

    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.set_xlabel("Task complexity $x_2$ (task units)")
    ax.set_ylabel("Skill requirement $x_3$ (task units)")
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.0, 10.0)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Wave arrival time $t_{\\mathrm{arr}}$ (yr)")
    fig.savefig(out_path)
    plt.close(fig)


def plot_fig7_frontier(
    out_path: Path,
    tasks_df: pd.DataFrame,
    baseline: dict[str, Any],
) -> None:
    """Figure 7: SCS static frontier R=psi(t) vs simulated TTE realised front A=0.5 at x1=8."""
    n0, n1, n2 = NORMAL_VECTOR
    x1_ref = 8.0
    y_line = np.linspace(1.5, 9.2, 200)
    times = baseline["times"]
    offset_t = baseline["offset_t"]

    fig, ax = plt.subplots(figsize=(7.0, 5.6))

    years = [
        (T_STEP_2026 + 1e-4, "2026 (Dec)", OKABE_ITO[0]),
        (2031.0, "2031", OKABE_ITO[2]),
        (2036.0, "2036", OKABE_ITO[1]),
    ]
    for yr, yr_lbl, col in years:
        psi_scs = float(psi_value(yr))
        z_scs = (psi_scs - n0 * x1_ref - n1 * y_line) / n2
        ax.plot(
            y_line,
            z_scs,
            color=col,
            linestyle="-",
            linewidth=2.3,
            alpha=0.55,
            label=f"SCS static {yr_lbl}",
        )

        psi_tte = float(np.interp(yr, times, offset_t))
        z_tte = (psi_tte - n0 * x1_ref - n1 * y_line) / n2
        ax.plot(
            y_line,
            z_tte,
            color=col,
            linestyle="--",
            linewidth=1.8,
            dashes=(5, 2.8),
            label=f"TTE realised ($A=0.5$) {yr_lbl}",
        )

    sizes = 45.0 + 900.0 * tasks_df["workforce_share"].to_numpy(dtype=float)
    ax.scatter(
        tasks_df["y"],
        tasks_df["z"],
        s=sizes,
        color="#333333",
        alpha=0.75,
        edgecolors="white",
        linewidths=0.6,
        zorder=5,
    )
    frontier_offsets: dict[int, tuple[float, float, str]] = {
        1: (0.08, 0.24, "left"),
        2: (0.10, -0.22, "left"),
        3: (-0.14, -0.22, "right"),
        4: (0.10, 0.22, "left"),
        5: (0.14, 0.22, "left"),
        6: (0.10, -0.26, "left"),
        7: (0.12, -0.22, "left"),
        8: (0.12, -0.22, "left"),
        9: (0.10, 0.20, "left"),
        10: (0.10, 0.22, "left"),
        11: (-0.18, -0.22, "right"),
        12: (-0.14, 0.20, "right"),
    }
    for _, row in tasks_df.iterrows():
        tid = int(row["task_id"])
        dx_f, dy_f, ha_f = frontier_offsets[tid]
        ax.text(
            float(row["y"]) + dx_f,
            float(row["z"]) + dy_f,
            str(row["short_name"]),
            fontsize=7.6,
            color="#222222",
            ha=ha_f,
            va="center",
        )

    ax.set_xlabel("Task complexity $x_2$ (index)")
    ax.set_ylabel("Skill requirement $x_3$ (index)")
    ax.set_xlim(1.5, 9.2)
    ax.set_ylim(0.5, 9.4)
    ax.grid(True)
    ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=7.6)
    fig.savefig(out_path)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------


def _json_safe(obj: Any) -> Any:
    """Convert numpy/float NaN/Inf values cleanly for JSON serialisation."""
    if isinstance(obj, dict):
        return {str(k): _json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_json_safe(v) for v in obj]
    if isinstance(obj, (np.floating, float)):
        val = float(obj)
        return None if (math.isnan(val) or math.isinf(val)) else val
    if isinstance(obj, (np.integer, int)):
        return int(obj)
    if isinstance(obj, np.ndarray):
        return _json_safe(obj.tolist())
    return obj


def main() -> None:
    """Execute full TTE calibration, projections, policy analysis, step, and 2-D PDE."""
    configure_matplotlib()
    repo_root = Path(__file__).resolve().parent.parent
    tasks_csv = repo_root / "src" / "scs" / "data" / "tasks.csv"
    out_dir = Path(__file__).resolve().parent / "out"
    out_dir.mkdir(parents=True, exist_ok=True)

    tasks_df = load_tasks(tasks_csv)

    # (a)-(b) Calibration
    calib = calibrate_model(tasks_df)
    fit_main = calib["main"]
    fit_myopic = calib["myopic"]
    tau_sens = calib["tau_sensitivity"]
    zeta_sens = calib["zeta_sensitivity"]

    def _strip_arrays(entry: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in entry.items() if k not in ("y_pred_logit", "A_pred")}

    fit_rows = [
        _strip_arrays(fit_main),
        _strip_arrays(fit_myopic),
        *[_strip_arrays(tau_sens[k]) for k in ("0.5", "1.0", "2.0")],
        *[zeta_sens[k] for k in ("0.5", "1.0", "2.0")],
    ]
    pd.DataFrame(fit_rows).to_csv(out_dir / "table_fit.csv", index=False)

    # (c) Baseline forward simulation (main spec) and myopic comparison (h=0)
    main_params = OdeParams(
        s=float(fit_main["s"]),
        tau=float(fit_main["tau"]),
        h=float(fit_main["h"]),
        zeta=math.inf,
    )
    baseline = run_scenario(tasks_df, main_params, stratum_shift=0.0, policy_delta=0.0)

    myopic_params = OdeParams(
        s=float(fit_myopic["s"]),
        tau=float(fit_myopic["tau"]),
        h=0.0,
        zeta=math.inf,
    )
    baseline_myopic = run_scenario(tasks_df, myopic_params, stratum_shift=0.0, policy_delta=0.0)

    eff_offset_obs = float(fit_main["effective_offset_2026_obs"])
    scs_psi_obs = float(psi_value(T_OBS))
    eff_lead_yrs = (eff_offset_obs - scs_psi_obs) / DRIFT_G

    def _at_year(mat: np.ndarray, yr: float) -> np.ndarray:
        idx = int(np.argmin(np.abs(baseline["times"] - yr)))
        return mat[:, idx]

    tasks_dyn_df = pd.DataFrame(
        {
            "task_id": tasks_df["task_id"].astype(int),
            "task": tasks_df["name"],
            "stage": tasks_df["stage"],
            "R_i": tasks_df["R_i"],
            "workforce_share": tasks_df["workforce_share"],
            "female_share": tasks_df["female_share"],
            "A_obs": tasks_df["observed_adoption"],
            "A_fit_2026": _at_year(baseline["A_mat"], T_OBS),
            "A_2028": _at_year(baseline["A_mat"], 2028.0),
            "A_2031": _at_year(baseline["A_mat"], 2031.0),
            "A_2036": _at_year(baseline["A_mat"], 2036.0),
            "A_2041": _at_year(baseline["A_mat"], 2041.0),
            "H_2026": _at_year(baseline["H_mat"], T_OBS),
            "H_2031": _at_year(baseline["H_mat"], 2031.0),
            "H_2041": _at_year(baseline["H_mat"], 2041.0),
            "crossing_year": baseline["crossing_labels"],
            "crossing_year_numeric": baseline["crossing_numeric"],
        }
    )
    tasks_dyn_df.to_csv(out_dir / "table_tasks_dynamic.csv", index=False)

    obs_scs_tot = baseline["snapshots"][f"{T_OBS:.2f}"]["scs_static_exposed_total_M"]
    obs_scs_fem = baseline["snapshots"][f"{T_OBS:.2f}"]["scs_static_exposed_female_M"]
    disp_rows = []
    for key in (f"{T_OBS:.2f}", f"{T_STEP_2026:.2f}", "2027", "2028", "2031", "2036", "2041"):
        row = dict(baseline["snapshots"][key])
        row["myopic_displaced_total_M"] = baseline_myopic["snapshots"][key]["tte_displaced_total_M"]
        row["myopic_displaced_female_M"] = baseline_myopic["snapshots"][key]["tte_displaced_female_M"]
        row["scs_incremental_over_2026_obs_total_M"] = row["scs_static_exposed_total_M"] - obs_scs_tot
        row["scs_incremental_over_2026_obs_female_M"] = row["scs_static_exposed_female_M"] - obs_scs_fem
        disp_rows.append(row)
    pd.DataFrame(disp_rows).to_csv(out_dir / "table_displacement.csv", index=False)

    # (d) Strata & policy counterfactuals
    scenarios: dict[str, dict[str, Any]] = {"medium_baseline": baseline}
    for s_name, s_shift in STRATA_SHIFTS.items():
        if s_name != "medium_baseline":
            scenarios[s_name] = run_scenario(tasks_df, main_params, stratum_shift=s_shift, policy_delta=0.0)
    for p_name, p_delta in POLICY_DELTAS.items():
        scenarios[p_name] = run_scenario(tasks_df, main_params, stratum_shift=0.0, policy_delta=p_delta)

    scen_order = [
        "medium_baseline",
        "small_stratum",
        "large_stratum",
        "duty_tti_exemption",
        "grid_bess",
        "automation_surcharge",
        "combined_exemption_bess",
    ]
    scen_matrix_rows: list[dict[str, Any]] = []
    for i, task_name in enumerate(tasks_df["name"]):
        r = {"item": f"{int(tasks_df['task_id'].iloc[i])}. {task_name}"}
        for sc in scen_order:
            r[sc] = scenarios[sc]["crossing_labels"][i]
        scen_matrix_rows.append(r)

    for metric_lbl, yr_key, field in [
        ("displaced_total_2031_M", "2031", "tte_displaced_total_M"),
        ("displaced_female_2031_M", "2031", "tte_displaced_female_M"),
        ("displaced_total_2036_M", "2036", "tte_displaced_total_M"),
        ("displaced_female_2036_M", "2036", "tte_displaced_female_M"),
        ("displaced_total_2041_M", "2041", "tte_displaced_total_M"),
        ("displaced_female_2041_M", "2041", "tte_displaced_female_M"),
    ]:
        r = {"item": metric_lbl}
        for sc in scen_order:
            r[sc] = round(float(scenarios[sc]["snapshots"][yr_key][field]), 4)
        scen_matrix_rows.append(r)
    pd.DataFrame(scen_matrix_rows).to_csv(out_dir / "table_scenarios.csv", index=False)

    # (e) Step-response illustration (h=0 for clarity, tau=1.0, main s)
    step_df, step_curves = simulate_step_response(s=float(fit_main["s"]), tau=float(fit_main["tau"]))
    step_df.to_csv(out_dir / "table_step.csv", index=False)

    # (f) 2-D PDE shock-wave demo (main s, tau=1.0, zeta=0.7, c=1.0)
    pde_demo = solve_pde_2d(
        tasks_df,
        s=float(fit_main["s"]),
        tau=float(fit_main["tau"]),
        zeta=0.7,
        c_target=1.0,
    )
    pde_demo["arrival_df"].to_csv(out_dir / "table_wave_arrival.csv", index=False)

    # Generate all 7 publication figures
    plot_fig1_fit(out_dir / "fig_tte1_fit.png", tasks_df, fit_main)
    plot_fig2_paths(out_dir / "fig_tte2_paths.png", tasks_df, baseline)
    plot_fig3_displacement(out_dir / "fig_tte3_displacement.png", baseline)
    plot_fig4_step(out_dir / "fig_tte4_step.png", step_df, step_curves)
    plot_fig5_wave(out_dir / "fig_tte5_wave.png", pde_demo)
    plot_fig6_arrival(out_dir / "fig_tte6_arrival.png", pde_demo)
    plot_fig7_frontier(out_dir / "fig_tte7_frontier.png", tasks_df, baseline)

    # Headline results JSON
    disp_comparison = {}
    for yr_key in ("2028", "2031", "2036", "2041"):
        snap_m = baseline["snapshots"][yr_key]
        snap_my = baseline_myopic["snapshots"][yr_key]
        disp_comparison[yr_key] = {
            "main_displaced_total_M": snap_m["tte_displaced_total_M"],
            "main_displaced_female_M": snap_m["tte_displaced_female_M"],
            "myopic_displaced_total_M": snap_my["tte_displaced_total_M"],
            "myopic_displaced_female_M": snap_my["tte_displaced_female_M"],
            "scs_static_exposed_total_M": snap_m["scs_static_exposed_total_M"],
            "scs_static_exposed_female_M": snap_m["scs_static_exposed_female_M"],
            "scs_incremental_over_2026_obs_total_M": snap_m["scs_static_exposed_total_M"] - obs_scs_tot,
            "scs_incremental_over_2026_obs_female_M": snap_m["scs_static_exposed_female_M"] - obs_scs_fem,
        }

    results = {
        "fit_main": _strip_arrays(fit_main),
        "fit_myopic": _strip_arrays(fit_myopic),
        "fit_sensitivity_tau": {k: _strip_arrays(v) for k, v in tau_sens.items()},
        "fit_sensitivity_zeta": zeta_sens,
        "effective_offset_2026_obs": eff_offset_obs,
        "effective_offset_2026_obs_spatial_spread": float(baseline["offset_spread"]),
        "scs_static_psi_2026_obs": scs_psi_obs,
        "effective_lead_years_2026_obs": eff_lead_yrs,
        "displacement_main_vs_myopic": disp_comparison,
        "forward_baseline": {
            "snapshots": baseline["snapshots"],
            "crossing_years": {
                str(tasks_df["name"].iloc[i]): {
                    "label": baseline["crossing_labels"][i],
                    "numeric": baseline["crossing_numeric"][i],
                }
                for i in range(len(tasks_df))
            },
        },
        "forward_myopic": {
            "snapshots": baseline_myopic["snapshots"],
            "crossing_years": {
                str(tasks_df["name"].iloc[i]): {
                    "label": baseline_myopic["crossing_labels"][i],
                    "numeric": baseline_myopic["crossing_numeric"][i],
                }
                for i in range(len(tasks_df))
            },
        },
        "scenarios": {
            sc: {
                "displaced_total_2031_M": scenarios[sc]["snapshots"]["2031"]["tte_displaced_total_M"],
                "displaced_female_2031_M": scenarios[sc]["snapshots"]["2031"]["tte_displaced_female_M"],
                "displaced_total_2036_M": scenarios[sc]["snapshots"]["2036"]["tte_displaced_total_M"],
                "displaced_female_2036_M": scenarios[sc]["snapshots"]["2036"]["tte_displaced_female_M"],
                "displaced_total_2041_M": scenarios[sc]["snapshots"]["2041"]["tte_displaced_total_M"],
                "displaced_female_2041_M": scenarios[sc]["snapshots"]["2041"]["tte_displaced_female_M"],
                "crossing_years": {
                    str(tasks_df["name"].iloc[i]): scenarios[sc]["crossing_labels"][i]
                    for i in range(len(tasks_df))
                },
            }
            for sc in scen_order
        },
        "step_response": step_df.to_dict(orient="records"),
        "pde_wave": {
            "parameters": {
                "s": float(fit_main["s"]),
                "tau_yr": float(fit_main["tau"]),
                "mu": pde_demo["mu"],
                "m": pde_demo["m"],
                "D": pde_demo["D"],
                "zeta": 0.7,
                "c_theoretical": 1.0,
                "lambda_screen": pde_demo["lambda_screen"],
                "damping_rate_per_yr": pde_demo["damping_rate"],
                "grid_shape": [101, 101],
                "dx": pde_demo["dx"],
                "dt": pde_demo["dt"],
            },
            "steady_max": pde_demo["steady_max"],
            "arrival_threshold_0p1_smax": pde_demo["arrival_threshold_0p1_smax"],
            "reached_fraction_0p1_smax": pde_demo["reached_fraction_0p1_smax"],
            "tasks_reached_count": int(pde_demo["arrival_df"]["arrival_time_0p1_smax_yr"].notna().sum()),
            "measured_front_speed_0p5_local": pde_demo["speed_0p5_local"],
            "measured_front_speed_leading_1e3": pde_demo["speed_leading_1e3"],
            "measured_front_speed_0p1_smax": pde_demo["speed_0p1_smax"],
            "task_arrivals": pde_demo["arrival_df"].to_dict(orient="records"),
        },
    }

    with (out_dir / "results.json").open("w", encoding="utf-8") as fh:
        json.dump(_json_safe(results), fh, indent=2)

    print("TTE simulation completed successfully. Outputs written to:", out_dir)
    print(
        f"Main fit (tau=1.0, m=0): s={fit_main['s']:.4f} (SE {fit_main['se_s']:.4f}), "
        f"h={fit_main['h']:.4f} yr (SE {fit_main['se_h']:.4f}), "
        f"R2_logit={fit_main['r2_logit']:.4f}, RMSE_A={fit_main['rmse_A']:.4f}, "
        f"rho={fit_main['spearman_rho']:.4f}, AIC={fit_main['aic']:.3f}"
    )
    print(
        f"Myopic fit (h=0, tau=1.0): s={fit_myopic['s']:.4f} (SE {fit_myopic['se_s']:.4f}), "
        f"SSE={fit_myopic['sse_logit']:.4f}, R2_logit={fit_myopic['r2_logit']:.4f}, "
        f"AIC={fit_myopic['aic']:.3f}"
    )
    print(
        f"2026.45 offset: effective={eff_offset_obs:.4f}, SCS static={scs_psi_obs:.4f}, "
        f"lead={eff_lead_yrs:.2f} yr"
    )
    for yr_key in ("2028", "2031", "2036", "2041"):
        dc = disp_comparison[yr_key]
        print(
            f"Displacement {yr_key}: Main {dc['main_displaced_total_M']:.3f}M "
            f"({dc['main_displaced_female_M']:.3f}M F) | "
            f"Myopic {dc['myopic_displaced_total_M']:.3f}M ({dc['myopic_displaced_female_M']:.3f}M F) | "
            f"SCS static {dc['scs_static_exposed_total_M']:.3f}M "
            f"({dc['scs_static_exposed_female_M']:.3f}M F)"
        )
    print(
        f"PDE speeds (c=1.0): 0.5_local={pde_demo['speed_0p5_local']:.3f}, "
        f"lead_1e3={pde_demo['speed_leading_1e3']:.3f}, "
        f"0.1_smax={pde_demo['speed_0p1_smax']:.3f}"
    )


if __name__ == "__main__":
    main()
