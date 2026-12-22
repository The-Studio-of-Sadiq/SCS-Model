"""SCS paper: all results in Sections 6-8, using published figures wherever a source exists. Writes out/."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm, spearmanr
import published_data as D

OUT = Path(__file__).parent / "out"
T = pd.read_csv(Path(__file__).parent.parent / "src/scs/data/tasks.csv")[["task_id", "name", "stage", "x", "y", "z"]]
X = T[["x", "y", "z"]].to_numpy(float)
A = np.array([-0.0767, 0.2073, 0.1788]); B = np.array([0.0628, 0.0305, 0.0612]); N = A - B
A0, L0, M0 = 1.5604, 1.4636, 10.5      # M0 only normalises the labour schedule; it cancels out of every break-even crew
PSI, CA, K = -0.0969, 9.81, 6.71
R = X @ N
ID = T.task_id.to_numpy()


def crf(r, n=7.0):
    r = np.asarray(r, float); s = np.where(r == 0, 1, r)
    return np.where(r == 0, 1 / n, s / (1 - (1 + s) ** -n))


def psi(r=0.0, u=1.0, wage=17000, d_cost=0.0):
    """Offset for the normalising crew M0. d_cost is a change in automation cost in USD/h, outside the capital charge."""
    return PSI + np.log(wage / 17000) - np.log((CA - K + K * 7 * crf(r) / u + d_cost) / CA)


def breakeven(ps, r_index=R):
    return M0 * np.exp(r_index - ps)


def noise(ids, crew):
    """Proposition 1 for a set of tasks at given crews."""
    k = [list(ID).index(i) for i in ids]
    ca = np.exp(A0 + X[k] @ A); cl = np.exp(L0 + X[k] @ B) * np.array(crew) / M0
    s = lambda v: float((norm.cdf(np.log(cl / ca) / v) * (cl - ca)).sum())
    out = {"below": int((ca < cl).sum()), "auto_all": ca.sum(), "manual_all": cl.sum(), "saving_exact": np.maximum(cl - ca, 0).sum()}
    out["case"] = "iii" if out["below"] == 0 else "i" if ca.sum() <= cl.sum() else "ii"
    out["sigma_bound"] = brentq(s, 1e-3, 100) if out["case"] == "ii" else None
    return out


def supporting():
    """Check of the labour slopes against proposed 2026 grade wages, and the implied automation cost by task (Table 4)."""
    w = np.log(pd.read_csv(Path(__file__).parent.parent / "src/scs/data/tasks.csv").monthly_wage_bdt_2026.to_numpy(float))
    Z = np.column_stack([np.ones(12), X]); b, *_ = np.linalg.lstsq(Z, w, rcond=None)
    e = w - Z @ b; se = np.sqrt(np.diag(np.linalg.inv(Z.T @ Z)) * (e @ e) / 8); ca = np.exp(A0 + X @ A)
    return {"wage_slopes": b[1:].tolist(), "wage_se": se[1:].tolist(), "automation_cost": [ca.mean(), ca.std(ddof=1), ca.min(), ca.max()]}


def main():
    rng = np.random.default_rng(20261223); n = 20000
    sl = lambda v: v * rng.normal(1, .15, (n, 3))
    nd = sl(A) - sl(B)
    Rd = np.einsum("nij,nj->ni", X + rng.normal(0, .5, (n, 12, 3)), nd)
    md = breakeven(psi(rng.uniform(0, .10, n), rng.uniform(.8, 1.4, n))[:, None], Rd)
    q = np.percentile(md, [5, 50, 95], axis=0)
    tab = T.assign(R=R, m_star=breakeven(PSI), m_star_r4=breakeven(psi(r=.04)), m_star_2023=breakeven(psi(wage=12500)),
                   m_star_no_premium=breakeven(PSI + np.log(CA / 7.5)), p5=q[0], p50=q[1], p95=q[2]).sort_values("R")
    tab.round(4).to_csv(OUT / "breakeven_crew.csv", index=False)
    crew = pd.DataFrame(D.CREW, columns="task_id basis low high source kind calculation".split())
    crew["m_star"] = breakeven(PSI)[crew.task_id - 1]; crew["m_star_r4"] = breakeven(psi(r=.04))[crew.task_id - 1]
    st = lambda lo, hi, m: "at or past parity" if lo >= m else "short of parity" if hi < m else "straddles"
    crew["r0"] = [st(a, b, m) for a, b, m in zip(crew.low, crew.high, crew.m_star)]
    crew["r4"] = [st(a, b, m) for a, b, m in zip(crew.low, crew.high, crew.m_star_r4)]
    crew["share_of_draws_low"] = [(md[:, i - 1] <= a).mean() for i, a in zip(crew.task_id, crew.low)]
    crew["share_of_draws_high"] = [(md[:, i - 1] <= a).mean() for i, a in zip(crew.task_id, crew.high)]
    crew.round(4).to_csv(OUT / "crew_comparison.csv", index=False)
    grid = pd.DataFrame([{"r": r, "u": u, "factor": float(np.exp(-(psi(r, u) - PSI)))} for r in (0, .04, .08, .12) for u in (.75, 1, 1.25, 1.5)])
    grid.round(4).to_csv(OUT / "finance_utilisation.csv", index=False)
    pol = {"wage 12,500": psi(wage=12500), "duty and TTI exemption": psi(d_cost=-1.0), "no diesel": psi(d_cost=-.24), "10% purchase surcharge": psi(d_cost=.599),
           "real cost of capital 4%": psi(r=.04), "utilisation +25%": psi(u=1.25), "no premium": PSI + np.log(CA / 7.5)}
    sec = pd.DataFrame([{"section": s, "share": v, "workers_m": D.WORKERS_M * v / 100, "female": D.FEMALE[s],
                         "women_m": D.WORKERS_M * v / 100 * D.FEMALE[s] / 100} for s, v in D.SECTION.items()])
    sec.round(4).to_csv(OUT / "section_workforce.csv", index=False)
    g = lambda ids: float(R[[i - 1 for i in ids]].mean())
    S = {"Cutting": g([1, 2, 5]), "Knitting": g([3]), "Sewing": g([4, 7, 11])}
    dec = {}
    for lab, fin in {"trimming, washing": [8, 9], "trimming, washing, packing": [6, 8, 9], "trimming, packing": [6, 8], "trimming": [8]}.items():
        s = {**S, "Finishing": g(fin)}; ks = list(D.DECLINE)
        dec[lab] = {"index": s, "rho_workers": spearmanr([s[k] for k in ks], [D.DECLINE[k][0] for k in ks])[0],
                    "rho_managers": spearmanr([s[k] for k in ks], [D.DECLINE[k][1] for k in ks])[0]}
    ids = [1, 2, 3, 5, 7, 9]
    res = {"breakeven": tab.round(3).to_dict("records"), "crew": crew.round(3).to_dict("records"), "grid": grid.round(3).to_dict("records"),
           "policy": {k: {"dpsi": float(v - PSI), "crew_change_pct": float(100 * (np.exp(PSI - v) - 1))} for k, v in pol.items()},
           "sections": sec.round(3).to_dict("records"), "decline": dec,
           "design_cutting_finishing_index": {"Design": g([1]), "Cutting": g([2, 5]), "Finishing": g([8, 9]), "Sewing": g([4, 7, 11])},
           "noise": {"lowest": noise(ids, [8, 6, 4, 7, 4, 12]), "highest headcount": noise(ids, [11, 10, 8, 10, 4, 15]), "lowest with output": noise(ids, [8, 6, 4, 13, 16.5, 12]), "highest with output": noise(ids, [11, 10, 8, 28, 16.5, 15])},
           "supporting": supporting(), "labour_per_worker_hour": 17000 * 1.4 / 208 / 122.81}
    (OUT / "results.json").write_text(json.dumps(res, indent=1, default=float))
    figures(tab, crew, sec, pol, dec["trimming, washing"]["index"])
    return res


def figures(tab, crew, sec, pol, S):
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300, "savefig.bbox": "tight"})
    blue, red, grey, org = "#0072B2", "#D55E00", "#666666", "#E69F00"
    fig, ax = plt.subplots(figsize=(7, 4.6))
    for s, c in zip(["Cutting", "Knitting", "Sewing", "Packing", "Finishing", "Washing", "QC", "Finish/QC"], ["#0072B2", "#56B4E9", "#D55E00", "#E69F00", "#009E73", "#CC79A7", "#999999", "#222222"]):
        k = T.stage == s; ax.scatter(T.y[k], T.z[k], s=70, color=c, label=s, zorder=3)
    off = {5: (8, -11), 3: (-14, 3), 1: (6, 5), 6: (6, -10), 2: (-14, -4)}
    for _, t in T.iterrows(): ax.annotate(str(t.task_id), (t.y, t.z), xytext=off.get(t.task_id, (7, 4)), textcoords="offset points")
    ax.set(xlabel="Complexity (y)", ylabel="Skill (z)", xlim=(0, 10), ylim=(0, 10)); ax.legend(frameon=False, fontsize=8, loc="upper left")
    fig.savefig(OUT / "fig1_task_space.png"); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7.4, 5))
    t = tab.iloc[::-1].reset_index(drop=True); y = np.arange(len(t))
    ax.hlines(y, t.p5, t.p95, color="#BBBBBB", lw=5, label="Break-even crew, 5–95% sensitivity range")
    ax.plot(t.m_star, y, "|", ms=15, mew=2.5, color="black", label="Break-even crew, no finance charge"); ax.plot(t.m_star_r4, y, "|", ms=15, mew=2.5, color=red, label="Break-even crew, 4% real cost of capital")
    pos = {i: k for k, i in enumerate(t.task_id)}; seen = {}
    for _, c in crew.iterrows():
        j = seen[c.task_id] = seen.get(c.task_id, 0) + 1; yy = pos[c.task_id] + (.22 if j == 1 else -.24); col = blue if c.basis == "headcount" else org
        ax.plot([c.low, c.high], [yy, yy], "-o", color=col, ms=5, lw=2)
    ax.plot([], [], "-o", color=blue, label="Published crew, change in headcount"); ax.plot([], [], "-o", color=org, label="Published crew, at equal output")
    ax.set_xscale("log"); ax.set_xticks([4, 6, 8, 10, 15, 20, 30, 50, 80]); ax.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter()); ax.minorticks_off()
    ax.set_yticks(y, t.name if False else t["name"]); ax.set_xlabel("Net manual workers replaced by one automated station (log scale)")
    ax.legend(frameon=False, fontsize=8, loc="upper right"); fig.savefig(OUT / "fig2_breakeven_crew.png"); plt.close(fig)
    fig, (a, b) = plt.subplots(2, 1, figsize=(7, 6))
    comp = [("Import duty, tax and clearing", .78), ("Floor and three-phase supply", .42), ("Training", .35), ("Transition", .30), ("Diesel backup", .24), ("Duty on spare parts", .22)][::-1]
    a.barh([c[0] for c in comp], [c[1] for c in comp], color=blue)
    for i, c in enumerate(comp): a.text(c[1] + .01, i, f"{c[1]:.2f}", va="center")
    a.set_xlabel("Assumed premium (USD per hour)")
    it = sorted([("Wage of 12,500, not 17,000", pol["wage 12,500"]), ("No Bangladesh premium", pol["no premium"]), ("Exemption from duty and tax", pol["duty and TTI exemption"]), ("No diesel backup", pol["no diesel"]),
                 ("10% surcharge on purchase", pol["10% purchase surcharge"]), ("4% real cost of capital", pol["real cost of capital 4%"]), ("Utilisation 25% higher", pol["utilisation +25%"])], key=lambda v: v[1])
    v = [100 * (np.exp(PSI - q) - 1) for _, q in it]; b.barh([i[0] for i in it], v, color=[red if q > 0 else blue for q in v]); b.axvline(0, color="black", lw=.8)
    for i, q in enumerate(v): b.text(q + (.6 if q > 0 else -.6), i, f"{q:+.0f}%", va="center", ha="left" if q > 0 else "right")
    b.set_xlim(-32, 44); b.set_xlabel("Change in the break-even crew of every task"); fig.tight_layout(); fig.savefig(OUT / "fig3_premium_and_changes.png"); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6, 3.8))
    for s, (w, m) in D.DECLINE.items():
        ax.scatter(S[s], w, color=blue, s=55, zorder=3); ax.scatter(S[s], m, facecolors="none", edgecolors=red, s=55, zorder=3); ax.annotate(s, (S[s], w), xytext=(7, 5), textcoords="offset points")
    ax.scatter([], [], color=blue, label="Workers' reports"); ax.scatter([], [], facecolors="none", edgecolors=red, label="Managers' interviews"); ax.legend(frameon=False)
    ax.set(xlabel="Mean task index of the stage", ylabel="Fall in workers per line (%)", ylim=(0, 58), xlim=(-.3, .34)); fig.savefig(OUT / "fig4_stage_decline.png"); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6.4, 3)); s = sec.iloc[::-1]
    ax.barh(s.section, s.women_m, color=org, label="Women"); ax.barh(s.section, s.workers_m - s.women_m, left=s.women_m, color=grey, label="Men")
    for i, (w, f) in enumerate(zip(s.workers_m, s.women_m)): ax.text(w + .02, i, f"{w:.2f} M, {100*f/w:.0f}% women", va="center")
    ax.set(xlabel="Workers (millions)", xlim=(0, 3)); ax.legend(frameon=False, loc="lower right"); fig.savefig(OUT / "fig5_sections.png"); plt.close(fig)


if __name__ == "__main__":
    r = main()
    for k in ("policy", "sections", "decline", "design_cutting_finishing_index", "noise", "labour_per_worker_hour", "grid"): print(k, json.dumps(r[k], default=lambda v: round(float(v), 4)))
    print(pd.read_csv(OUT / "breakeven_crew.csv").drop(columns=["x", "y", "z"]).round(2).to_string()); print(pd.read_csv(OUT / "crew_comparison.csv").drop(columns=["source", "kind", "calculation"]).round(2).to_string())
