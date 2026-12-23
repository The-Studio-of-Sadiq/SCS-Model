"""Publication figures reproducing the SCS paper's visualisations."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from scs.costs import automation_premium_decomposition
from scs.frontier import compute_task_frontier_table, psi_projection, stratum_offset
from scs.gender import exposure_by_regime
from scs.params import CostParams, ReferenceCosts
from scs.tasks import load_tasks


def _ensure_parent(path: Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def plot_fig1_task_space_3d(
    out_path: Path,
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    threshold: float = 0.35,
) -> Path:
    """Figure 1: 3D task space Omega=[0,10]^3 colored by high adoption (>=35%) with 2026 plane."""
    df = load_tasks() if tasks_df is None else tasks_df.copy()
    p = params or CostParams()
    psi_2026 = stratum_offset(stratum="medium", year=2026, params=p)
    n0, n1, n2 = p.normal_vector

    fig = plt.figure(figsize=(10, 7.5))
    ax = fig.add_subplot(111, projection="3d")

    high = df["observed_adoption"] >= threshold
    sizes = 80.0 + 1800.0 * df["workforce_share"].to_numpy(dtype=float)

    for is_high, label, color in [
        (True, f"High adoption (>= {int(threshold * 100)}%)", "#1b7837"),
        (False, f"Low adoption (< {int(threshold * 100)}%)", "#d95f02"),
    ]:
        sub = df[high == is_high]
        s_sub = sizes[high.to_numpy() == is_high]
        ax.scatter(
            sub["x"],
            sub["y"],
            sub["z"],
            c=color,
            s=s_sub,
            alpha=0.88,
            edgecolors="black",
            linewidths=0.6,
            label=label,
        )

    for _, row in df.iterrows():
        ax.text(
            float(row["x"]) + 0.08,
            float(row["y"]) + 0.08,
            float(row["z"]) + 0.12,
            f"{int(row['task_id'])}. {row['name'][:16]}",
            fontsize=7.5,
        )

    # Frontier plane: n0*x + n1*y + n2*z = psi_2026  => z = (psi_2026 - n0*x - n1*y) / n2
    gx, gy = np.meshgrid(np.linspace(5.5, 9.5, 16), np.linspace(1.5, 9.0, 16))
    gz = np.clip((psi_2026 - n0 * gx - n1 * gy) / n2, 0.0, 10.0)
    ax.plot_surface(gx, gy, gz, alpha=0.18, color="#2b83ba", edgecolor="none")

    ax.set_xlabel("Task intensity (x)")
    ax.set_ylabel("Task complexity (y)")
    ax.set_zlabel("Skill requirement (z)")
    ax.set_xlim(5.0, 9.8)
    ax.set_ylim(1.5, 9.2)
    ax.set_zlim(1.5, 9.2)
    ax.set_title("Figure 1: RMG Task Space and 2026 Medium-Stratum Automation Frontier")
    ax.legend(loc="upper left")
    fig.tight_layout()

    target = _ensure_parent(out_path)
    fig.savefig(target, dpi=200)
    plt.close(fig)
    return target


def plot_fig2_frontier_ranking(
    out_path: Path,
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
) -> Path:
    """Figure 2: Tasks ranked by automation index R_i with 2023/2026/DC/2031 psi lines."""
    p = params or CostParams()
    table = compute_task_frontier_table(tasks_df=tasks_df, params=p, stratum="medium")

    psi_2023 = stratum_offset("medium", 2023, params=p)
    psi_2026 = stratum_offset("medium", 2026, params=p)
    psi_dc = stratum_offset("medium", 2026, params=p, developed_country=True)
    psi_2031 = stratum_offset("medium", 2031, params=p)

    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    y_pos = np.arange(len(table))
    r_vals = table["R_i"].to_numpy(dtype=float)
    bar_colors = ["#1b7837" if r < psi_2026 else "#762a83" for r in r_vals]

    ax.barh(y_pos, r_vals, color=bar_colors, alpha=0.85, edgecolor="black", linewidth=0.5)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(table["name"])
    ax.invert_yaxis()

    for val, lbl, ls, col in [
        (psi_2023, f"2023 (psi={psi_2023:+.3f})", ":", "#636363"),
        (psi_2026, f"2026 (psi={psi_2026:+.3f})", "-", "#d95f02"),
        (psi_dc, f"DC 2026 (psi={psi_dc:+.3f})", "--", "#2b83ba"),
        (psi_2031, f"2031 (psi={psi_2031:+.3f})", "-.", "#1b7837"),
    ]:
        ax.axvline(val, linestyle=ls, linewidth=1.8, color=col, label=lbl)

    for idx, r_val in enumerate(r_vals):
        offset = 0.03 if r_val >= 0 else -0.03
        ha = "left" if r_val >= 0 else "right"
        ax.text(r_val + offset, idx, f"{r_val:+.3f}", va="center", ha=ha, fontsize=8)

    ax.set_xlabel("Automation Index R_i (automatable iff R_i < psi)")
    ax.set_title("Figure 2: Task Automation Index Ranking vs. Frontier Offsets (psi)")
    ax.set_xlim(-0.75, 1.95)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    ax.legend(loc="center right", fontsize=8.5)
    fig.tight_layout()

    target = _ensure_parent(out_path)
    fig.savefig(target, dpi=200)
    plt.close(fig)
    return target


def plot_fig3_premium_and_shift(
    out_path: Path,
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    ref: ReferenceCosts | None = None,
) -> Path:
    """Figure 3: Two-panel plot of Bangladesh automation premium & y-z frontier shift."""
    p = params or CostParams()
    r = ref or ReferenceCosts()
    df = load_tasks() if tasks_df is None else tasks_df
    prem_df = automation_premium_decomposition(r)
    prem_parts = prem_df[prem_df["component"] != "TOTAL_PREMIUM"].copy()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5))

    # Left panel: premium decomposition bar chart
    ax1.barh(
        prem_parts["component"],
        prem_parts["usd_per_h"],
        color="#e66101",
        alpha=0.88,
        edgecolor="black",
        linewidth=0.5,
    )
    ax1.invert_yaxis()
    for idx, val in enumerate(prem_parts["usd_per_h"]):
        ax1.text(float(val) + 0.015, idx, f"${val:.2f}/h", va="center", fontsize=8.5)
    ax1.set_xlabel("Cost Premium (USD / operating hour)")
    ax1.set_title(
        f"Bangladesh Automation Premium: ${r.premium.total:.2f}/h "
        f"(+{r.premium.pct_of_dc():.1f}% vs. DC)"
    )
    ax1.set_xlim(0.0, 0.96)
    ax1.grid(axis="x", linestyle=":", alpha=0.5)

    # Right panel: frontier line in y-z plane at mean x = 7.91
    x_mean = float(df["x"].mean())
    n0, n1, n2 = p.normal_vector
    y_grid = np.linspace(1.5, 9.0, 100)

    psi_bd_2026 = stratum_offset("medium", 2026, params=p, ref=r)
    psi_dc_2026 = stratum_offset("medium", 2026, params=p, developed_country=True, ref=r)
    psi_bd_2031 = stratum_offset("medium", 2031, params=p, ref=r)

    for psi_val, label, ls, col in [
        (psi_bd_2026, f"BD 2026 (psi={psi_bd_2026:+.3f})", "-", "#d95f02"),
        (psi_dc_2026, f"DC 2026 (psi={psi_dc_2026:+.3f})", "--", "#2b83ba"),
        (psi_bd_2031, f"BD 2031 (psi={psi_bd_2031:+.3f})", "-.", "#1b7837"),
    ]:
        z_line = (psi_val - n0 * x_mean - n1 * y_grid) / n2
        ax2.plot(y_grid, z_line, linestyle=ls, linewidth=2.0, color=col, label=label)

    ax2.scatter(
        df["y"],
        df["z"],
        s=60 + 900 * df["workforce_share"],
        c=df["observed_adoption"],
        cmap="viridis",
        edgecolors="black",
        linewidths=0.6,
        alpha=0.9,
    )
    for _, row in df.iterrows():
        ax2.text(
            float(row["y"]) + 0.1,
            float(row["z"]) + 0.1,
            str(int(row["task_id"])),
            fontsize=7.5,
        )

    ax2.set_xlabel("Task complexity (y)")
    ax2.set_ylabel("Skill requirement (z)")
    ax2.set_title(f"Frontier Shift in y-z Plane (evaluated at mean x={x_mean:.2f})")
    ax2.set_xlim(1.5, 9.0)
    ax2.set_ylim(1.5, 9.5)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.legend(loc="upper right", fontsize=8)

    fig.suptitle("Figure 3: Automation Cost Premium and Frontier Displacement", y=1.01)
    fig.tight_layout()

    target = _ensure_parent(out_path)
    fig.savefig(target, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return target


def plot_fig4_gender_exposure(
    out_path: Path,
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
) -> Path:
    """Figure 4: Task-level gender-vs-automation-index bubble chart (2026 & 2031 frontiers)."""
    p = params or CostParams()
    table = compute_task_frontier_table(tasks_df=tasks_df, params=p, stratum="medium")
    psi_2026 = stratum_offset("medium", 2026, params=p)
    psi_2031 = stratum_offset("medium", 2031, params=p)

    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    sizes = 120.0 + 3800.0 * table["workforce_share"].to_numpy(dtype=float)
    scatter = ax.scatter(
        table["R_i"],
        100.0 * table["female_share"],
        s=sizes,
        c=table["observed_adoption"],
        cmap="RdYlGn",
        vmin=0.0,
        vmax=0.85,
        alpha=0.88,
        edgecolors="black",
        linewidths=0.7,
    )
    cbar = fig.colorbar(scatter, ax=ax)
    cbar.set_label("Adoption Rate (authors' estimate)")

    for _, row in table.iterrows():
        ax.text(
            float(row["R_i"]) + 0.03,
            100.0 * float(row["female_share"]) + 1.2,
            f"{int(row['task_id'])}. {row['name'][:18]}",
            fontsize=7.5,
        )

    ax.axvline(psi_2026, color="#d95f02", linestyle="-", linewidth=1.8, label="BD 2026 Frontier")
    ax.axvline(psi_2031, color="#1b7837", linestyle="--", linewidth=1.8, label="BD 2031 Frontier")
    ax.axhline(
        53.6, color="#636363", linestyle=":", linewidth=1.2, label="Sector female share (53.6%)"
    )

    ax.set_xlabel("Automation Index R_i (left of frontier = exposed)")
    ax.set_ylabel("Female Workforce Share (%, authors' estimate)")
    ax.set_title("Figure 4: Gender Composition vs. Automation Exposure (Bubble = Workforce Share)")
    ax.set_xlim(-0.70, 1.95)
    ax.set_ylim(5.0, 82.0)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="lower right", fontsize=8.5)
    fig.tight_layout()

    target = _ensure_parent(out_path)
    fig.savefig(target, dpi=200)
    plt.close(fig)
    return target


def plot_fig5_frontier_over_time(
    out_path: Path,
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
) -> Path:
    """Figure 5: Frontier offset psi(t) trajectory (2023–2035) and exposed worker share."""
    p = params or CostParams()
    df = load_tasks() if tasks_df is None else tasks_df
    years = np.arange(2023, 2036, dtype=float)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2))

    for stratum, col, ls in [
        ("small", "#762a83", ":"),
        ("medium", "#d95f02", "-"),
        ("large", "#1b7837", "--"),
    ]:
        psi_t = psi_projection(years, stratum=stratum, params=p)
        ax1.plot(
            years, psi_t, color=col, linestyle=ls, linewidth=2.0, label=f"{stratum.title()} firm"
        )

    psi_dc = psi_projection(years, stratum="medium", params=p, developed_country=True)
    ax1.plot(
        years, psi_dc, color="#2b83ba", linestyle="-.", linewidth=1.8, label="DC Counterfactual"
    )
    ax1.axhline(0.0, color="black", linewidth=0.8, alpha=0.5)
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Frontier Offset psi(t)")
    ax1.set_title("Projected Frontier Offset Trajectory (d psi/dt = +0.074/yr)")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper left", fontsize=8.5)

    exp_df = exposure_by_regime(df, params=p)
    x_idx = np.arange(len(exp_df))
    width = 0.38
    ax2.bar(
        x_idx - width / 2,
        exp_df["workers_exposed_m"],
        width=width,
        color="#2b83ba",
        label="Total Workers Exposed (M)",
    )
    ax2.bar(
        x_idx + width / 2,
        exp_df["women_exposed_m"],
        width=width,
        color="#e66101",
        label="Female Workers Exposed (M)",
    )
    ax2.set_xticks(x_idx)
    ax2.set_xticklabels(exp_df["regime"], rotation=25, ha="right", fontsize=8)
    ax2.set_ylabel("Exposed Workers (Millions)")
    ax2.set_title("Workforce and Gender Exposure Across Regimes")
    ax2.grid(axis="y", linestyle=":", alpha=0.5)
    ax2.legend(loc="upper left", fontsize=8.5)

    fig.suptitle("Figure 5: Frontier Evolution and Workforce Exposure", y=1.01)
    fig.tight_layout()

    target = _ensure_parent(out_path)
    fig.savefig(target, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return target


def generate_all_figures(
    out_dir: str | Path,
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    ref: ReferenceCosts | None = None,
) -> dict[str, Path]:
    """Render all 5 publication figures to ``out_dir`` and return file paths."""
    base = Path(out_dir)
    base.mkdir(parents=True, exist_ok=True)
    df = load_tasks() if tasks_df is None else tasks_df
    p = params or CostParams()
    r = ref or ReferenceCosts()

    return {
        "fig1_task_space_3d": plot_fig1_task_space_3d(
            base / "fig1_task_space_3d.png", tasks_df=df, params=p
        ),
        "fig2_frontier_ranking": plot_fig2_frontier_ranking(
            base / "fig2_frontier_ranking.png", tasks_df=df, params=p
        ),
        "fig3_premium_and_shift": plot_fig3_premium_and_shift(
            base / "fig3_premium_and_shift.png", tasks_df=df, params=p, ref=r
        ),
        "fig4_gender_exposure": plot_fig4_gender_exposure(
            base / "fig4_gender_exposure.png", tasks_df=df, params=p
        ),
        "fig5_frontier_over_time": plot_fig5_frontier_over_time(
            base / "fig5_frontier_over_time.png", tasks_df=df, params=p
        ),
    }
