"""Sequential task coupling (Eq. 15) and Bellman backward-induction DP (Eq. 16)."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from scs.costs import task_costs_for_regime
from scs.decision import deterministic_decision
from scs.params import COUPLING_KAPPA, CostParams, StratumName
from scs.tasks import load_tasks


@dataclass(frozen=True)
class DPResult:
    """Result from solving the sequential coupled automation Bellman DP (Eq. 16)."""

    decisions: np.ndarray
    total_cost: float
    independent_decisions: np.ndarray
    independent_cost_uncoupled: float
    independent_cost_evaluated_coupled: float
    value_table: np.ndarray
    policy_table: np.ndarray
    switched_indices: list[int]


def evaluate_coupled_cost(
    decisions: np.ndarray | list[int],
    c_a: np.ndarray | list[float],
    c_l: np.ndarray | list[float],
    kappa: np.ndarray | list[float],
) -> float:
    """Evaluate total sequential cost under Eq. 15 coupling:

        c_L(tau_{i+1} | D_i) = c_L(tau_{i+1}) * (1 + kappa_i * D_i), with D_0 = 0.
    """
    d = np.asarray(decisions, dtype=int)
    ca = np.asarray(c_a, dtype=float)
    cl = np.asarray(c_l, dtype=float)
    k = np.asarray(kappa, dtype=float)

    n = len(d)
    if len(ca) != n or len(cl) != n:
        raise ValueError("decisions, c_a, and c_l must have identical length N.")
    if n > 0 and len(k) != max(n - 1, 0):
        raise ValueError("kappa must have length N - 1.")

    total = 0.0
    for i in range(n):
        if d[i] == 1:
            total += float(ca[i])
        else:
            mult = 1.0 + (float(k[i - 1]) * int(d[i - 1]) if i > 0 else 0.0)
            total += float(cl[i]) * mult
    return total


def solve_bellman_dp(
    c_a: np.ndarray | list[float],
    c_l: np.ndarray | list[float],
    kappa: np.ndarray | list[float],
) -> DPResult:
    """Solve sequential task automation by exact backward induction (Eq. 16):

        V_i(D_{i-1}) = min_{D_i in {0,1}} {
            D_i * c_A_i + (1 - D_i) * c_L_i * (1 + kappa_{i-1} * D_{i-1}) + V_{i+1}(D_i)
        },  V_{N+1} = 0, D_0 = 0.
    """
    ca = np.asarray(c_a, dtype=float)
    cl = np.asarray(c_l, dtype=float)
    k = np.asarray(kappa, dtype=float)
    n = len(ca)
    if n == 0:
        raise ValueError("Task chain must contain at least one stage.")
    if len(cl) != n or len(k) != n - 1:
        raise ValueError("Expected len(c_l) == N and len(kappa) == N - 1.")

    v_table = np.zeros((n + 1, 2), dtype=float)
    policy = np.zeros((n, 2), dtype=int)

    for i in range(n - 1, -1, -1):
        k_prev = float(k[i - 1]) if i > 0 else 0.0
        for d_prev in (0, 1):
            if i == 0 and d_prev == 1:
                # D_0 = 0 is fixed; mirror d_prev=0 entry cleanly
                v_table[i, d_prev] = v_table[i, 0]
                policy[i, d_prev] = policy[i, 0]
                continue
            cost_manual = float(cl[i]) * (1.0 + k_prev * d_prev) + v_table[i + 1, 0]
            cost_auto = float(ca[i]) + v_table[i + 1, 1]
            if cost_auto < cost_manual:
                v_table[i, d_prev] = cost_auto
                policy[i, d_prev] = 1
            else:
                v_table[i, d_prev] = cost_manual
                policy[i, d_prev] = 0

    opt_d = np.zeros(n, dtype=int)
    d_prev = 0
    for i in range(n):
        d_i = int(policy[i, d_prev])
        opt_d[i] = d_i
        d_prev = d_i

    indep_d = np.asarray(deterministic_decision(ca, cl), dtype=int)
    indep_uncoupled = float(np.sum(indep_d * ca + (1 - indep_d) * cl))
    indep_coupled = evaluate_coupled_cost(indep_d, ca, cl, k)
    switched = [idx for idx in range(n) if int(opt_d[idx]) != int(indep_d[idx])]

    return DPResult(
        decisions=opt_d,
        total_cost=float(v_table[0, 0]),
        independent_decisions=indep_d,
        independent_cost_uncoupled=indep_uncoupled,
        independent_cost_evaluated_coupled=indep_coupled,
        value_table=v_table,
        policy_table=policy,
        switched_indices=switched,
    )


def solve_brute_force(
    c_a: np.ndarray | list[float],
    c_l: np.ndarray | list[float],
    kappa: np.ndarray | list[float],
) -> tuple[np.ndarray, float]:
    """Exhaustive 2^N search for verifying Bellman DP on small N (N <= 20)."""
    ca = np.asarray(c_a, dtype=float)
    cl = np.asarray(c_l, dtype=float)
    k = np.asarray(kappa, dtype=float)
    n = len(ca)
    if n > 20:
        raise ValueError("Brute-force solver is restricted to N <= 20.")

    best_cost = float("inf")
    best_d = np.zeros(n, dtype=int)
    for mask in range(1 << n):
        d = np.array([(mask >> bit) & 1 for bit in range(n)], dtype=int)
        cost = evaluate_coupled_cost(d, ca, cl, k)
        if cost < best_cost:
            best_cost = cost
            best_d = d
    return best_d, float(best_cost)


def solve_rmg_stage_chain(
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    stratum: StratumName = "medium",
    year: int = 2026,
    developed_country: bool = False,
) -> tuple[pd.DataFrame, DPResult]:
    """Solve the 5-stage RMG pipeline (Cutting -> Sewing -> QC -> Finishing -> Packing)
    using Appendix A coupling parameters: Cutting->Sewing (-0.08), Sewing->QC (+0.10),
    QC->Finishing (+0.12), Finishing->Packing (+0.15).
    """
    df = load_tasks() if tasks_df is None else tasks_df.copy()
    costs_df = task_costs_for_regime(
        df, params=params, stratum=stratum, year=year, developed_country=developed_country
    )

    stage_map = {
        "Cutting": "Cutting",
        "Knitting": "Cutting",
        "Sewing": "Sewing",
        "QC": "QC",
        "Finish/QC": "QC",
        "Washing": "Finishing",
        "Finishing": "Finishing",
        "Packing": "Packing",
    }
    costs_df["pipeline_stage"] = costs_df["stage"].map(stage_map)
    stage_order = ["Cutting", "Sewing", "QC", "Finishing", "Packing"]

    stage_rows = []
    for st in stage_order:
        sub = costs_df[costs_df["pipeline_stage"] == st]
        weights = sub["workforce_share"].to_numpy(dtype=float)
        weights = weights / np.sum(weights)
        c_a_stage = float(np.sum(weights * sub["c_a"].to_numpy(dtype=float)))
        c_l_stage = float(np.sum(weights * sub["c_l"].to_numpy(dtype=float)))
        stage_rows.append(
            {
                "pipeline_stage": st,
                "n_tasks": int(len(sub)),
                "c_a_stage": round(c_a_stage, 4),
                "c_l_stage": round(c_l_stage, 4),
            }
        )

    stage_df = pd.DataFrame(stage_rows)
    kappa = np.array(
        [
            COUPLING_KAPPA["Cutting->Sewing"],
            COUPLING_KAPPA["Sewing->QC"],
            COUPLING_KAPPA["Sewing/QC->Finishing"],
            COUPLING_KAPPA["Finishing->Packing"],
        ],
        dtype=float,
    )
    dp_res = solve_bellman_dp(
        stage_df["c_a_stage"].to_numpy(dtype=float),
        stage_df["c_l_stage"].to_numpy(dtype=float),
        kappa,
    )
    stage_df["kappa_to_next"] = list(kappa) + [np.nan]
    stage_df["independent_D"] = dp_res.independent_decisions
    stage_df["dp_optimal_D"] = dp_res.decisions
    stage_df["switched_by_dp"] = stage_df["independent_D"] != stage_df["dp_optimal_D"]
    return stage_df, dp_res


def solve_rmg_task_chain(
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    stratum: StratumName = "medium",
    year: int = 2026,
    developed_country: bool = False,
) -> tuple[pd.DataFrame, DPResult]:
    """Solve the 12-task ordered RMG chain with Appendix A kappa across stage transitions."""
    df = load_tasks() if tasks_df is None else tasks_df.copy()
    costs_df = task_costs_for_regime(
        df, params=params, stratum=stratum, year=year, developed_country=developed_country
    )

    stage_rank = {
        "Cutting": 0,
        "Knitting": 1,
        "Sewing": 2,
        "QC": 3,
        "Finish/QC": 4,
        "Washing": 5,
        "Finishing": 6,
        "Packing": 7,
    }
    macro_stage = {
        "Cutting": "Cutting",
        "Knitting": "Cutting",
        "Sewing": "Sewing",
        "QC": "QC",
        "Finish/QC": "QC",
        "Washing": "Finishing",
        "Finishing": "Finishing",
        "Packing": "Packing",
    }
    costs_df["stage_rank"] = costs_df["stage"].map(stage_rank)
    costs_df["macro_stage"] = costs_df["stage"].map(macro_stage)
    ordered = costs_df.sort_values(["stage_rank", "task_id"]).reset_index(drop=True)

    transition_kappa = {
        ("Cutting", "Sewing"): COUPLING_KAPPA["Cutting->Sewing"],
        ("Sewing", "QC"): COUPLING_KAPPA["Sewing->QC"],
        ("QC", "Finishing"): COUPLING_KAPPA["Sewing/QC->Finishing"],
        ("Finishing", "Packing"): COUPLING_KAPPA["Finishing->Packing"],
    }
    kappas = []
    for i in range(len(ordered) - 1):
        s_curr = str(ordered.loc[i, "macro_stage"])
        s_next = str(ordered.loc[i + 1, "macro_stage"])
        kappas.append(transition_kappa.get((s_curr, s_next), 0.0))

    dp_res = solve_bellman_dp(
        ordered["c_a"].to_numpy(dtype=float),
        ordered["c_l"].to_numpy(dtype=float),
        np.array(kappas, dtype=float),
    )
    ordered["kappa_to_next"] = kappas + [np.nan]
    ordered["independent_D"] = dp_res.independent_decisions
    ordered["dp_optimal_D"] = dp_res.decisions
    ordered["switched_by_dp"] = ordered["independent_D"] != ordered["dp_optimal_D"]
    return ordered, dp_res
