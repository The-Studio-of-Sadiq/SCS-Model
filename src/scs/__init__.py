"""Static Cost Substitution (SCS) replication package for Bangladesh's RMG industry."""

from scs.costs import (
    automation_cost,
    automation_premium_decomposition,
    automation_reference_cost,
    check_rbtc_condition,
    labour_cost,
    labour_reference_cost,
    premium_summary,
)
from scs.coupling import evaluate_coupled_cost, solve_bellman_dp, solve_brute_force
from scs.decision import (
    automation_intensity,
    check_proposition_1,
    deterministic_decision,
    expected_cost,
    labour_demand,
    probit_adoption_prob,
    realised_cost,
)
from scs.estimation import compute_roc_auc, estimate_structural_ols, estimate_weighted_probit
from scs.frontier import (
    automation_index,
    classify_tasks,
    compute_task_frontier_table,
    frontier_normal,
    frontier_offset,
    psi_projection,
    stratum_offset,
    threshold_time_brentq,
    threshold_time_closed_form,
)
from scs.gender import compute_exposure, exposure_by_regime, exposure_by_stratum
from scs.params import (
    COUPLING_KAPPA,
    STRATA,
    CostParams,
    PremiumComponents,
    ReferenceCosts,
    Stratum,
)
from scs.policy import (
    PolicyLever,
    default_policy_levers,
    delta_psi_automation_cost,
    delta_psi_labour_cost,
    simulate_policy_levers,
)
from scs.report import reproduce_all
from scs.tasks import Task, load_calibration, load_cells_36, load_task_objects, load_tasks
from scs.validation import spearman_validation, validation_table

__version__ = "0.1.0"

__all__ = [
    "COUPLING_KAPPA",
    "CostParams",
    "PolicyLever",
    "PremiumComponents",
    "ReferenceCosts",
    "STRATA",
    "Stratum",
    "Task",
    "__version__",
    "automation_cost",
    "automation_index",
    "automation_intensity",
    "automation_premium_decomposition",
    "automation_reference_cost",
    "check_proposition_1",
    "check_rbtc_condition",
    "classify_tasks",
    "compute_exposure",
    "compute_roc_auc",
    "compute_task_frontier_table",
    "default_policy_levers",
    "delta_psi_automation_cost",
    "delta_psi_labour_cost",
    "deterministic_decision",
    "estimate_structural_ols",
    "estimate_weighted_probit",
    "evaluate_coupled_cost",
    "expected_cost",
    "exposure_by_regime",
    "exposure_by_stratum",
    "frontier_normal",
    "frontier_offset",
    "labour_cost",
    "labour_demand",
    "labour_reference_cost",
    "load_calibration",
    "load_cells_36",
    "load_task_objects",
    "load_tasks",
    "premium_summary",
    "probit_adoption_prob",
    "psi_projection",
    "realised_cost",
    "reproduce_all",
    "simulate_policy_levers",
    "solve_bellman_dp",
    "solve_brute_force",
    "spearman_validation",
    "stratum_offset",
    "threshold_time_brentq",
    "threshold_time_closed_form",
    "validation_table",
]
