"""TTE v4: every number in Section 5 and 6, from published adoption figures only. Writes out_v4/.

Inputs: published figures in ../scs_paper/published_data.py; task scores (assumed, as in SCS) in ../src/scs/data/tasks.csv.
The estimated adoption, workforce and female shares in tasks.csv are not used.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.special import expit, logit
from scipy.stats import t as student

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "scs_paper"))
import published_data as D  # noqa: E402
import tte_sim as sim  # noqa: E402  (solvers and plots only)

plt = sim.plt
OUT = HERE / "out_v4"
N = sim.NORMAL_VECTOR
TASKS = pd.read_csv(HERE.parent / "src/scs/data/tasks.csv")[["task_id", "name", "stage", "x", "y", "z"]]
R = dict(zip(TASKS.task_id, TASKS[["x", "y", "z"]].to_numpy(float) @ N))
WAGE = {2013: 5300, 2018: 8000, 2023: 12500, 2026: 17000}   # statutory, except 2026 (proposed)
PSI = {y: -0.0969 + np.log(w / 17000) for y, w in WAGE.items()}   # SCS offset, crew of 10.5
STEP = np.log(17000 / 12500)
M0 = 10.5
POLICY = {"Duty and tax exemption": 0.1075, "Grid or battery supply replaces diesel": 0.0248, "Automation surcharge": -0.0593}
STAGES = {"Design": [1], "Cutting": [2, 5], "Finishing": [8, 9], "Sewing": [4, 7, 11]}   # as in SCS Table 9


def fit(r, a, psi_ref):
    """Static logit: logit A = (psi_eff - R) / s, by least squares."""
    r, y = np.array(r, float), logit(np.array(a, float))
    X = np.c_[np.ones(len(r)), r]
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e, df = y - X @ b, len(r) - 2
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (e @ e) / df)
    half = student.ppf(.975, df) * se[1]
    s, off = -1 / b[1], -b[0] / b[1]
    v = np.array([1, psi_ref]); cov = np.linalg.inv(X.T @ X) * (e @ e) / df
    p = 2 * student.sf(abs(v @ b) / np.sqrt(v @ cov @ v), df)   # H0: the curve crosses one half at the model offset
    return {"n": len(r), "slope": b[1], "slope_ci": [b[1] - half, b[1] + half], "s": s, "psi_eff": off, "psi_ref": psi_ref, "p_no_gap": p,
            "gap": off - psi_ref, "implied_crew": M0 * np.exp(off - psi_ref), "R2": 1 - e @ e / ((y - y.mean()) ** 2).sum()}


def fits():
    ids = list(D.IFACTORY)
    st = {k: np.mean([R[i] for i in v]) for k, v in STAGES.items()}
    wb = {k: (100 - D.FAT_BASIC[k]) / 100 for k in STAGES}
    auto = dict(wb, Sewing=D.FAT_SEWING["automated"] / 100)
    k3 = ["Design", "Cutting", "Finishing"]
    f = lambda j: [D.IFACTORY[i][j] / 100 for i in ids]
    r = [R[i] for i in ids]
    return {
        "iFactory, industry average": fit(r, f(3), PSI[2023]),
        "iFactory, woven": fit(r, f(0), PSI[2023]),
        "World Bank, sewing = automated": fit([st[k] for k in STAGES], [auto[k] for k in STAGES], PSI[2018]),
        "World Bank, without sewing": fit([st[k] for k in k3], [wb[k] for k in k3], PSI[2018]),
        "World Bank, sewing = beyond basic": fit([st[k] for k in STAGES], [wb[k] for k in STAGES], PSI[2018]),
    }, st, wb, auto


def response(a0, s, years, tau=1.0, shift=STEP):
    """Adoption after a permanent shift in the offset, from an observed share, other things equal: exact overdamped solution."""
    return expit(logit(a0) + shift / s * (1 - np.exp(-np.asarray(years, float) / tau)))


def inertial(theta0, target, s, zeta, tau=1.0, exact=True, t_end=12.0, n=2401):
    """Uniform inertial response to a step, with (free energy) or without (LQ) the velocity-squared term."""
    mu = tau * s
    m = mu ** 2 / (4 * zeta ** 2 * s)

    def rhs(_, y):
        q = .5 * m * (1 - 2 * expit(y[0])) * y[1] ** 2 if exact else 0
        return [y[1], (-q - mu * y[1] - s * (y[0] - target)) / m]
    t = np.linspace(0, t_end, n)
    return t, expit(solve_ivp(rhs, (0, t_end), [theta0, 0], t_eval=t, rtol=1e-9, atol=1e-11).y[0])


def main():
    OUT.mkdir(exist_ok=True)
    sim.configure_matplotlib()
    F, st, wb, auto = fits()
    main_s = F["iFactory, industry average"]["s"]
    s_range = [F["World Bank, without sewing"]["s"], main_s]   # spans the four fits with the expected sign
    name = dict(zip(TASKS.task_id, TASKS.name))
    rows = []
    for i, v in D.IFACTORY.items():
        a = v[3] / 100
        rows.append({"task": name[i], "R": R[i], "adoption": a,
                     **{f"yr1_s{k}": float(response(a, s, 1)) for k, s in zip(("low", "high"), s_range)},
                     **{f"long_s{k}": float(response(a, s, 99)) for k, s in zip(("low", "high"), s_range)},
                     **{f"shift_to_half_s{k}": float(-logit(a) * s) for k, s in zip(("low", "high"), s_range)}})
    resp = pd.DataFrame(rows)
    resp.to_csv(OUT / "wage_step_response.csv", index=False)
    pd.DataFrame(F).T.to_csv(OUT / "fits.csv")

    diff, over = {}, {}
    for z in (.5, 1.0):
        for lab_s, sv in zip(("low", "high"), s_range):
            diff[f"zeta{z}_s{lab_s}"] = max(
                np.abs(inertial(th0, th0 + STEP / sv, sv, z)[1] - inertial(th0, th0 + STEP / sv, sv, z, exact=False)[1]).max()
                for th0 in np.linspace(-3, 1, 17))
        for ex in (True, False):
            _, a = inertial(0, STEP / main_s, main_s, z, exact=ex)
            end = expit(STEP / main_s)
            over[f"zeta{z}_{'exact' if ex else 'lq'}"] = max(0, (a.max() - end) / (end - .5))

    step_df, curves = sim.simulate_step_response(main_s, 1.0)
    step_df.to_csv(OUT / "step.csv", index=False)
    pde = sim.solve_pde_2d(TASKS, main_s)
    pde["arrival_df"].to_csv(OUT / "wave_arrival.csv", index=False)
    sim.plot_fig4_step(OUT / "fig3_step.png", step_df, curves)
    sim.plot_fig5_wave(OUT / "fig4_wave.png", pde)
    sim.plot_fig6_arrival(OUT / "fig5_arrival.png", pde)

    # Figure 1: published adoption and the fitted curves
    fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.7), sharey=True)
    g = np.linspace(-.7, 1.1, 200)
    curve = lambda k: expit((F[k]["psi_eff"] - g) / F[k]["s"])
    ids = list(D.IFACTORY)
    lab = {5: "Cutting", 6: "RFID", 10: "AI inspection"}
    for j, col, mk, k, l in ((3, "#0072B2", "o", "iFactory, industry average", "Average"), (0, "#D55E00", "s", "iFactory, woven", "Woven factories")):
        ax[0].plot(g, 100 * curve(k), color=col, lw=1.2)
        ax[0].scatter([R[i] for i in ids], [D.IFACTORY[i][j] for i in ids], color=col, marker=mk, s=34, zorder=3, label=l)
    for i in ids:
        ax[0].annotate(lab[i], (R[i], D.IFACTORY[i][0]), xytext=(4, 6), textcoords="offset points", fontsize=8.5)
    ax[0].set_title("(a) iFactory, 2025–26", fontsize=10)
    ax[1].plot(g, 100 * curve("World Bank, sewing = automated"), color="#009E73", lw=1.2)
    ax[1].scatter([st[k] for k in STAGES], [100 * auto[k] for k in STAGES], color="#009E73", s=34, zorder=3, label="Automated sewing; others beyond basic")
    ax[1].scatter([st["Sewing"]], [100 * wb["Sewing"]], facecolors="none", edgecolors="#009E73", s=38, zorder=3, label="Sewing beyond basic")
    for k in STAGES:
        ax[1].annotate(k, (st[k], 100 * auto[k]), xytext=(-46, -11) if k == "Finishing" else (5, 5), textcoords="offset points", fontsize=8.5)
    ax[1].set_title("(b) World Bank, 2019–20", fontsize=10)
    for a in ax:
        a.set_xlabel("Task index $R$"); a.grid(True); a.set_ylim(0, 100); a.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, .8))
    ax[0].set_ylabel("Adoption (%)")
    fig.savefig(OUT / "fig1_adoption.png"); plt.close(fig)

    # Figure 2: response to the proposed wage step
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    t = np.linspace(0, 8, 200)
    for i, col in zip(ids, ("#0072B2", "#D55E00", "#009E73")):
        a = D.IFACTORY[i][3] / 100
        grid = np.array([response(a, s, t, tau) for s in np.linspace(*s_range, 9) for tau in (.5, 1, 2)])
        ax.fill_between(t, 100 * grid.min(0), 100 * grid.max(0), color=col, alpha=.18, lw=0)
        ax.plot(t, 100 * response(a, main_s, t), color=col, lw=1.8)
        ax.text(8.1, 100 * response(a, main_s, 8), lab[i], color=col, va="center", fontsize=9)
    ax.set_xlim(0, 8); ax.set_ylim(0, 60); ax.grid(True)
    ax.set_xlabel("Years after the wage step"); ax.set_ylabel("Adoption (%)")
    fig.savefig(OUT / "fig2_response.png"); plt.close(fig)

    res = {"fits": F, "stage_index": st, "s_range": s_range, "psi": PSI, "wage_step": STEP, "wage_log_rise_2013_2026": np.log(17000 / 5300),
           "norm_n": float(np.linalg.norm(N)), "front_move_wage_step": STEP / float(np.linalg.norm(N)),
           "timing_ratio_to_complexity": (N / N[1]).tolist(), "policy_vs_wage_step": {k: v / STEP for k, v in POLICY.items()},
           "response": rows, "exact_vs_lq_max_diff": diff, "overshoot": over,
           "wave": {k: pde[k] for k in ("lambda_screen", "speed_leading_1e3", "D", "m", "dt")}}
    (OUT / "results.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=lambda v: round(float(v), 4)))
    print(step_df[["zeta", "overshoot_A_pct", "overshoot_theta_pct", "peak_time_yr"]]); print(pde["arrival_df"][["task", "dist_from_shock", "arrival_time_0p5_local_yr"]])


if __name__ == "__main__":
    main()
