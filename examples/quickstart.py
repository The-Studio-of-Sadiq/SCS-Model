"""Quickstart walkthrough of the `scs-model` replication package."""

from __future__ import annotations

from scs import (
    CostParams,
    ReferenceCosts,
    check_proposition_1,
    check_rbtc_condition,
    compute_task_frontier_table,
    exposure_by_regime,
    load_tasks,
    premium_summary,
    simulate_policy_levers,
    spearman_validation,
)
from scs.costs import task_costs_for_regime
from scs.coupling import solve_rmg_stage_chain


def main() -> None:
    params = CostParams()
    ref = ReferenceCosts()
    tasks = load_tasks()

    print("1. RBTC Condition (Eq. 3):", check_rbtc_condition(params))
    print("2. Automation Cost Premium Summary:", premium_summary(ref))
    print("3. Spearman Validation:", spearman_validation(tasks, params))

    frontier = compute_task_frontier_table(tasks, params)
    print("\n4. Frontier Ranking (Table 7):")
    f_cols = ["frontier_rank", "name", "R_i", "auto_2023", "auto_2026", "auto_2031"]
    print(frontier[f_cols].to_string(index=False))

    print("\n5. Gender & Workforce Exposure (Table 8):")
    print(exposure_by_regime(tasks, params).to_string(index=False))

    print("\n6. Policy Counterfactuals (Table 9):")
    pol_df = simulate_policy_levers(tasks, params=params, ref=ref)
    p_cols = ["lever", "delta_psi", "tasks_exposed", "workers_exposed_m"]
    print(pol_df[p_cols].to_string(index=False))

    costs_2026 = task_costs_for_regime(tasks, params=params, stratum="medium", year=2026)
    prop1 = check_proposition_1(costs_2026["c_a"].to_numpy(), costs_2026["c_l"].to_numpy())
    print("\n7. Proposition 1 Holds:", prop1["holds"])

    stage_df, dp_res = solve_rmg_stage_chain(tasks, params=params, stratum="medium", year=2026)
    print("8. Sequential DP Total Cost (5-stage pipeline):", round(dp_res.total_cost, 4))
    s_cols = ["pipeline_stage", "independent_D", "dp_optimal_D", "switched_by_dp"]
    print(stage_df[s_cols].to_string(index=False))


if __name__ == "__main__":
    main()
