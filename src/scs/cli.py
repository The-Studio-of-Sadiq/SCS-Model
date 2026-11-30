"""Command-line interface (`scs`) for reproducing paper results and exploring scenarios."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from scs.costs import automation_cost, labour_cost, regime_reference_costs
from scs.coupling import solve_rmg_stage_chain, solve_rmg_task_chain
from scs.decision import deterministic_decision, probit_adoption_prob
from scs.frontier import (
    automation_index,
    classify_tasks,
    stratum_offset,
    threshold_time_closed_form,
)
from scs.gender import compute_exposure
from scs.params import CostParams, StratumName
from scs.policy import simulate_policy_levers
from scs.report import df_to_markdown, reproduce_all
from scs.tasks import load_tasks


def build_parser() -> argparse.ArgumentParser:
    """Construct the ``scs`` argument parser."""
    parser = argparse.ArgumentParser(
        prog="scs",
        description="Static Cost Substitution (SCS) model CLI for Bangladesh RMG automation.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_rep = sub.add_parser("reproduce", help="Reproduce all paper tables and figures.")
    p_rep.add_argument("--out", default="results/", help="Output directory (default: results/).")

    p_front = sub.add_parser("frontier", help="Inspect the automation frontier for a regime.")
    p_front.add_argument("--year", type=int, default=2026, help="Target year (default: 2026).")
    p_front.add_argument(
        "--stratum",
        choices=["small", "medium", "large"],
        default="medium",
        help="Firm size stratum (default: medium).",
    )
    p_front.add_argument("--dc", action="store_true", help="Use developed-country counterfactual.")

    p_task = sub.add_parser("task", help="Evaluate a single task coordinate (x, y, z).")
    p_task.add_argument("--x", type=float, required=True, help="Routine intensity x in [0, 10].")
    p_task.add_argument("--y", type=float, required=True, help="Physical complexity y in [0, 10].")
    p_task.add_argument("--z", type=float, required=True, help="Cognitive skill z in [0, 10].")
    p_task.add_argument("--year", type=int, default=2026, help="Target year (default: 2026).")
    p_task.add_argument(
        "--stratum",
        choices=["small", "medium", "large"],
        default="medium",
        help="Firm size stratum (default: medium).",
    )
    p_task.add_argument("--sigma", type=float, default=1.0, help="Probit noise scale sigma.")

    p_pol = sub.add_parser("policy", help="Simulate Table 9 policy counterfactual levers.")
    p_pol.add_argument("--year", type=int, default=2026, help="Base year (default: 2026).")
    p_pol.add_argument(
        "--stratum",
        choices=["small", "medium", "large"],
        default="medium",
        help="Base stratum (default: medium).",
    )

    p_dp = sub.add_parser("dp", help="Solve sequential coupled automation via Bellman DP.")
    p_dp.add_argument("--year", type=int, default=2026, help="Target year (default: 2026).")
    p_dp.add_argument(
        "--stratum",
        choices=["small", "medium", "large"],
        default="medium",
        help="Firm size stratum (default: medium).",
    )
    p_dp.add_argument(
        "--chain",
        choices=["stages", "tasks"],
        default="stages",
        help="Solve 5-stage pipeline or 12-task ordered chain (default: stages).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point for the ``scs`` console script."""
    parser = build_parser()
    args = parser.parse_args(argv)
    params = CostParams()

    if args.command == "reproduce":
        out = reproduce_all(args.out)
        print(f"Reproduction complete -> {out['out_dir']}")
        print(f"Summary: {out['summary_path']}")
        return 0

    if args.command == "frontier":
        stratum: StratumName = args.stratum
        psi = stratum_offset(
            stratum=stratum, year=args.year, params=params, developed_country=args.dc
        )
        tasks = load_tasks()
        classified = classify_tasks(tasks, psi=psi, params=params).sort_values("R_i")
        exp = compute_exposure(tasks, psi=psi, params=params)
        regime_tag = "DC" if args.dc else "BD"
        print(
            f"Frontier [{regime_tag}, {stratum}, {args.year}]: psi={psi:+.4f}, "
            f"exposed={exp['n_tasks_exposed']}/12 tasks, "
            f"{exp['workers_exposed_m']:.3f}M workers ({exp['workers_exposed_pct']:.1f}%), "
            f"{exp['women_exposed_m']:.3f}M women ({exp['women_exposed_pct_of_female']:.1f}%)"
        )
        cols = ["task_id", "name", "stage", "R_i", "margin_psi_minus_R", "automatable"]
        print(df_to_markdown(classified[cols]))
        return 0

    if args.command == "task":
        for axis, val in (("x", args.x), ("y", args.y), ("z", args.z)):
            if not (0.0 <= val <= 10.0):
                parser.error(f"Coordinate --{axis}={val} must lie in [0, 10].")
        stratum = args.stratum
        c_bar_a, c_bar_l = regime_reference_costs(params=params, stratum=stratum, year=args.year)
        c_a = float(automation_cost(args.x, args.y, args.z, c_bar_a, params=params))
        c_l = float(labour_cost(args.x, args.y, args.z, c_bar_l, params=params))
        r_i = float(automation_index(args.x, args.y, args.z, params=params))
        psi = stratum_offset(stratum=stratum, year=args.year, params=params)
        psi_2026 = stratum_offset(stratum=stratum, year=2026, params=params)
        t_star = float(threshold_time_closed_form(r_i, psi_0=psi_2026, drift=params.drift_per_year))
        prob = float(probit_adoption_prob(c_a, c_l, sigma=args.sigma))
        det = int(deterministic_decision(c_a, c_l))
        print(f"Task ({args.x:.2f}, {args.y:.2f}, {args.z:.2f}) | {stratum} {args.year}:")
        print(f"  c_A = ${c_a:.4f}/h, c_L = ${c_l:.4f}/h")
        print(f"  R_i = {r_i:+.4f}, psi = {psi:+.4f}, automatable = {r_i < psi} (D* = {det})")
        print(f"  Probit P(D=1 | sigma={args.sigma:.2f}) = {prob:.4f}")
        print(f"  Threshold year t* = {t_star:.2f}")
        return 0

    if args.command == "policy":
        df = simulate_policy_levers(base_stratum=args.stratum, base_year=args.year, params=params)
        cols = [
            "lever",
            "delta_psi",
            "new_psi",
            "tasks_exposed",
            "delta_tasks",
            "workers_exposed_m",
            "women_exposed_m",
        ]
        print(df_to_markdown(df[cols]))
        return 0

    if args.command == "dp":
        if args.chain == "stages":
            chain_df, res = solve_rmg_stage_chain(
                params=params, stratum=args.stratum, year=args.year
            )
            cols = [
                "pipeline_stage",
                "c_a_stage",
                "c_l_stage",
                "kappa_to_next",
                "independent_D",
                "dp_optimal_D",
                "switched_by_dp",
            ]
        else:
            chain_df, res = solve_rmg_task_chain(
                params=params, stratum=args.stratum, year=args.year
            )
            cols = [
                "task_id",
                "name",
                "macro_stage",
                "c_a",
                "c_l",
                "kappa_to_next",
                "independent_D",
                "dp_optimal_D",
                "switched_by_dp",
            ]

        print(
            f"Bellman DP ({args.chain}, {args.stratum} {args.year}): "
            f"DP cost={res.total_cost:.4f} vs "
            f"independent coupled cost={res.independent_cost_evaluated_coupled:.4f}, "
            f"switched indices={res.switched_indices}"
        )
        print(df_to_markdown(chain_df[cols]))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
