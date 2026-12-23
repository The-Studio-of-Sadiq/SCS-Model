"""Build all paper replication tables, Markdown summaries, and output bundles."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from scs.costs import automation_premium_decomposition, check_rbtc_condition
from scs.coupling import solve_rmg_stage_chain
from scs.estimation import estimate_structural_ols, estimate_weighted_probit
from scs.figures import generate_all_figures
from scs.frontier import compute_task_frontier_table
from scs.gender import exposure_by_regime
from scs.params import PUBLISHED_TABLE5, PUBLISHED_TABLE6, CostParams, ReferenceCosts
from scs.policy import simulate_policy_levers
from scs.tasks import load_cells_36, load_tasks
from scs.validation import validation_table


def df_to_markdown(df: pd.DataFrame) -> str:
    """Format a DataFrame as a GitHub-flavored Markdown table without external dependencies."""
    headers = [str(c) for c in df.columns]
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for _, row in df.iterrows():
        cells = []
        for val in row:
            if isinstance(val, float):
                if pd.isna(val):
                    cells.append("")
                elif abs(val) < 1e4:
                    formatted = f"{val:.4f}".rstrip("0").rstrip(".")
                    cells.append("0" if formatted == "-0" else formatted)
                else:
                    cells.append(f"{val:.4g}")
            else:
                cells.append(str(val))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def build_table5_structural_ols(cells_df: pd.DataFrame | None = None) -> pd.DataFrame:
    """Build Table 5 comparing published OLS structural estimates and 36-cell re-estimates."""
    res = estimate_structural_ols(cells_df)
    pub_a = PUBLISHED_TABLE5["ln_c_a"]
    pub_l = PUBLISHED_TABLE5["ln_c_l"]

    rows = [
        (
            "const",
            pub_a["const"],
            res.params_a["const"],
            res.se_a["const"],
            pub_l["const"],
            res.params_l["const"],
            res.se_l["const"],
        ),
        (
            "x (phi / eta0)",
            pub_a["phi"],
            res.params_a["x"],
            res.se_a["x"],
            pub_l["eta0"],
            res.params_l["x"],
            res.se_l["x"],
        ),
        (
            "y (delta1 / eta1)",
            pub_a["delta1"],
            res.params_a["y"],
            res.se_a["y"],
            pub_l["eta1"],
            res.params_l["y"],
            res.se_l["y"],
        ),
        (
            "z (delta2 / eta2)",
            pub_a["delta2"],
            res.params_a["z"],
            res.se_a["z"],
            pub_l["eta2"],
            res.params_l["z"],
            res.se_l["z"],
        ),
        (
            "medium",
            pub_a["medium"],
            res.params_a["is_medium"],
            res.se_a["is_medium"],
            pub_l["medium"],
            res.params_l["is_medium"],
            res.se_l["is_medium"],
        ),
        (
            "large",
            pub_a["large"],
            res.params_a["is_large"],
            res.se_a["is_large"],
            pub_l["large"],
            res.params_l["is_large"],
            res.se_l["is_large"],
        ),
        ("R2", pub_a["r2"], res.r2_a, float("nan"), pub_l["r2"], res.r2_l, float("nan")),
    ]
    return pd.DataFrame(
        [
            {
                "term": t,
                "pub_ln_c_a": round(pa, 4),
                "reest_ln_c_a": round(ra, 4),
                "se_ln_c_a": round(sa, 4) if pd.notna(sa) else float("nan"),
                "pub_ln_c_l": round(pl, 4),
                "reest_ln_c_l": round(rl, 4),
                "se_ln_c_l": round(sl, 4) if pd.notna(sl) else float("nan"),
            }
            for t, pa, ra, sa, pl, rl, sl in rows
        ]
    )


def build_table6_probit(cells_df: pd.DataFrame | None = None) -> pd.DataFrame:
    """Build Table 6 comparing published probit specs and reconstructed 36-cell GLM fits."""
    df = load_cells_36() if cells_df is None else cells_df
    base_fit = estimate_weighted_probit(df, include_strata=False)
    strat_fit = estimate_weighted_probit(df, include_strata=True)
    pub_b = PUBLISHED_TABLE6["base"]
    pub_s = PUBLISHED_TABLE6["stratum"]

    rows = [
        (
            "const (beta0)",
            pub_b["beta0"],
            base_fit.params["const"],
            pub_s["beta0"],
            strat_fit.params["const"],
            float("nan"),
        ),
        (
            "x (beta1)",
            pub_b["beta1"],
            base_fit.params["x"],
            pub_s["beta1"],
            strat_fit.params["x"],
            strat_fit.ame["x"],
        ),
        (
            "y (beta2)",
            pub_b["beta2"],
            base_fit.params["y"],
            pub_s["beta2"],
            strat_fit.params["y"],
            strat_fit.ame["y"],
        ),
        (
            "z (beta3)",
            pub_b["beta3"],
            base_fit.params["z"],
            pub_s["beta3"],
            strat_fit.params["z"],
            strat_fit.ame["z"],
        ),
        (
            "medium",
            float("nan"),
            float("nan"),
            pub_s["medium"],
            strat_fit.params["is_medium"],
            strat_fit.ame["is_medium"],
        ),
        (
            "large",
            float("nan"),
            float("nan"),
            pub_s["large"],
            strat_fit.params["is_large"],
            strat_fit.ame["is_large"],
        ),
        ("AUC", pub_b["auc"], base_fit.auc, pub_s["auc"], strat_fit.auc, float("nan")),
        (
            "Accuracy (0.35)",
            pub_b["accuracy"],
            base_fit.accuracy,
            pub_s["accuracy"],
            strat_fit.accuracy,
            float("nan"),
        ),
    ]
    return pd.DataFrame(
        [
            {
                "term": t,
                "pub_base": round(pb, 4) if pd.notna(pb) else float("nan"),
                "reest_base": round(rb, 4) if pd.notna(rb) else float("nan"),
                "pub_stratum": round(ps, 4) if pd.notna(ps) else float("nan"),
                "reest_stratum": round(rs, 4) if pd.notna(rs) else float("nan"),
                "stratum_ame": round(ame, 4) if pd.notna(ame) else float("nan"),
            }
            for t, pb, rb, ps, rs, ame in rows
        ]
    )


def build_all_tables(
    tasks_df: pd.DataFrame | None = None,
    cells_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    ref: ReferenceCosts | None = None,
) -> dict[str, pd.DataFrame]:
    """Compute all replication tables as pandas DataFrames."""
    p = params or CostParams()
    r = ref or ReferenceCosts()
    t_df = load_tasks() if tasks_df is None else tasks_df
    c_df = load_cells_36() if cells_df is None else cells_df

    stage_df, _ = solve_rmg_stage_chain(tasks_df=t_df, params=p, stratum="medium", year=2026)

    return {
        "table1_task_inventory": t_df,
        "table2_reference_costs_premium": automation_premium_decomposition(r),
        "table5_structural_ols": build_table5_structural_ols(c_df),
        "table6_probit": build_table6_probit(c_df),
        "table7_frontier_ranking": compute_task_frontier_table(tasks_df=t_df, params=p),
        "table7b_validation": validation_table(tasks_df=t_df, params=p),
        "table8_gender_exposure": exposure_by_regime(tasks_df=t_df, params=p),
        "table9_policy_levers": simulate_policy_levers(tasks_df=t_df, params=p, ref=r),
        "appendix_a_coupling_dp": stage_df,
    }


def reproduce_all(out_dir: str | Path) -> dict[str, Any]:
    """Generate all replication tables (CSV + Markdown), figures, and summary report."""
    base = Path(out_dir)
    tables_dir = base / "tables"
    figures_dir = base / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    p = CostParams()
    r = ReferenceCosts()
    t_df = load_tasks()
    c_df = load_cells_36()

    tables = build_all_tables(tasks_df=t_df, cells_df=c_df, params=p, ref=r)
    table_paths: dict[str, tuple[Path, Path]] = {}
    for name, df in tables.items():
        csv_path = tables_dir / f"{name}.csv"
        md_path = tables_dir / f"{name}.md"
        df.to_csv(csv_path, index=False, encoding="utf-8")
        md_path.write_text(df_to_markdown(df) + "\n", encoding="utf-8")
        table_paths[name] = (csv_path, md_path)

    figure_paths = generate_all_figures(figures_dir, tasks_df=t_df, params=p, ref=r)

    rbtc = check_rbtc_condition(p)
    ols = estimate_structural_ols(c_df)
    summary_lines = [
        "# SCS Model Replication Report",
        "",
        f"- **Normal vector n**: `{p.normal_vector}`",
        f"- **RBTC condition (Eq. 3)**: `delta1 - eta1 = {rbtc['delta1_minus_eta1']:.4f}`, "
        f"`delta2 - eta2 = {rbtc['delta2_minus_eta2']:.4f}` (holds: `{rbtc['rbtc_holds']}`)",
        f"- **Joint RBTC Wald chi2 (reconstructed 36 cells)**: `{ols.rbtc_joint_chi2:.2f}` "
        f"(p = `{ols.rbtc_joint_p:.2e}`)",
        f"- **Benchmark medium c_bar_A**: `${r.c_bar_A:.2f}/h` vs DC "
        f"`${ReferenceCosts.developed_country().c_bar_A:.2f}/h` "
        f"(premium `${r.premium.total:.2f}/h`, `+{r.premium.pct_of_dc():.1f}%`)",
        "",
        "**Data status.** Task-level adoption, female share, workforce share and rank are the "
        "authors' estimates with no published source. They have been withdrawn from the revised "
        "paper. Results that use them are not empirical evidence: the matching columns of "
        "Tables 1 and 7, Tables 6, 7b and 8, Appendix A, and the colours and bubble sizes in "
        "Figures 1, 3 and 4, and the worker totals in Figure 5. Task scores and cost slopes "
        "are assumptions.",
        "",
        "## Generated Tables",
        "",
    ]
    for name in tables:
        summary_lines.append(f"- `{name}`: `tables/{name}.csv`, `tables/{name}.md`")
    summary_lines.extend(["", "## Generated Figures", ""])
    for name, fig_path in figure_paths.items():
        summary_lines.append(f"- `{name}`: `figures/{fig_path.name}`")

    summary_path = base / "summary.md"
    summary_path.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")

    return {
        "out_dir": base,
        "summary_path": summary_path,
        "tables": tables,
        "table_paths": table_paths,
        "figure_paths": figure_paths,
    }
