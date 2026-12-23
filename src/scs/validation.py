"""Rank-order comparison of the automation frontier index R_i with the authors' estimates.

The adoption and rank columns are the authors' own estimates, so these correlations are
a consistency check and not empirical validation.
"""

from __future__ import annotations

from typing import Any

import pandas as pd
from scipy.stats import spearmanr

from scs.frontier import automation_index
from scs.params import CostParams
from scs.tasks import load_tasks


def spearman_validation(
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
) -> dict[str, Any]:
    """Compute Spearman rank correlations of R_i against:

    1. Adoption order estimated by the authors (``historical_rank``,
       target rho = 0.8531, p = 0.0004)
    2. Inverse of the authors' adoption estimates (``-observed_adoption``,
       target rho = 0.7762, p = 0.0030)
    """
    p = params or CostParams()
    df = load_tasks() if tasks_df is None else tasks_df.copy()
    r_vals = automation_index(
        df["x"].to_numpy(dtype=float),
        df["y"].to_numpy(dtype=float),
        df["z"].to_numpy(dtype=float),
        params=p,
    )
    hist_rank = df["historical_rank"].to_numpy(dtype=float)
    inv_adopt = -df["observed_adoption"].to_numpy(dtype=float)

    res_hist = spearmanr(r_vals, hist_rank)
    res_inv = spearmanr(r_vals, inv_adopt)
    return {
        "spearman_historical_rho": float(res_hist.statistic),
        "spearman_historical_p": float(res_hist.pvalue),
        "spearman_inverse_adoption_rho": float(res_inv.statistic),
        "spearman_inverse_adoption_p": float(res_inv.pvalue),
        "n_tasks": int(len(df)),
    }


def validation_table(
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
) -> pd.DataFrame:
    """Return a tidy DataFrame comparing computed Spearman validation metrics to targets."""
    res = spearman_validation(tasks_df=tasks_df, params=params)
    return pd.DataFrame(
        [
            {
                "test": "Spearman(R_i, authors' estimated adoption rank)",
                "rho": round(res["spearman_historical_rho"], 4),
                "p_value": round(res["spearman_historical_p"], 4),
                "paper_target_rho": 0.8531,
                "paper_target_p": 0.0004,
            },
            {
                "test": "Spearman(R_i, inverse of authors' adoption estimates)",
                "rho": round(res["spearman_inverse_adoption_rho"], 4),
                "p_value": round(res["spearman_inverse_adoption_p"], 4),
                "paper_target_rho": 0.7762,
                "paper_target_p": 0.0030,
            },
        ]
    )
