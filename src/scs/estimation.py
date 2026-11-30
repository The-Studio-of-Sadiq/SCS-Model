"""Structural OLS estimation, joint RBTC Wald/t-tests, and weighted probit estimation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import norm

from scs.tasks import load_cells_36


@dataclass(frozen=True)
class StructuralOLSResult:
    """Estimated structural log-cost equations (Table 5) and joint RBTC Wald tests."""

    params_a: dict[str, float]
    se_a: dict[str, float]
    r2_a: float
    params_l: dict[str, float]
    se_l: dict[str, float]
    r2_l: float
    rbtc_delta1_minus_eta1: float
    rbtc_se_complexity: float
    rbtc_t_complexity: float
    rbtc_p_complexity: float
    rbtc_delta2_minus_eta2: float
    rbtc_se_skill: float
    rbtc_t_skill: float
    rbtc_p_skill: float
    rbtc_joint_chi2: float
    rbtc_joint_p: float
    n_cells: int


@dataclass(frozen=True)
class ProbitResult:
    """Estimated weighted probit adoption model (Table 6) with AUC, accuracy, and AMEs."""

    include_strata: bool
    params: dict[str, float]
    se: dict[str, float]
    ame: dict[str, float]
    auc: float
    accuracy: float
    threshold: float
    log_likelihood: float
    pseudo_r2: float
    n_cells: int


def compute_roc_auc(y_true: np.ndarray | list[int], y_score: np.ndarray | list[float]) -> float:
    """Compute ROC AUC via the Mann–Whitney U rank statistic using numpy (handles ties)."""
    y_bin = np.asarray(y_true, dtype=int)
    scores = np.asarray(y_score, dtype=float)
    n_pos = int(np.sum(y_bin == 1))
    n_neg = int(np.sum(y_bin == 0))
    if n_pos == 0 or n_neg == 0:
        raise ValueError("ROC AUC requires both positive and negative observations.")

    order = np.argsort(scores, kind="mergesort")
    sorted_scores = scores[order]
    n = len(scores)
    ranks = np.empty(n, dtype=float)

    i = 0
    while i < n:
        j = i
        while j + 1 < n and sorted_scores[j + 1] == sorted_scores[i]:
            j += 1
        avg_rank = 0.5 * ((i + 1) + (j + 1))
        ranks[i : j + 1] = avg_rank
        i = j + 1

    orig_ranks = np.empty(n, dtype=float)
    orig_ranks[order] = ranks
    rank_sum_pos = float(np.sum(orig_ranks[y_bin == 1]))
    u_stat = rank_sum_pos - 0.5 * n_pos * (n_pos + 1)
    return float(u_stat / (n_pos * n_neg))


def estimate_structural_ols(cells_df: pd.DataFrame | None = None) -> StructuralOLSResult:
    """Estimate Eq. 1 & Eq. 2 in logs via OLS and test RBTC (Eq. 3) jointly.

    Uses a stacked SUR-style regression (72 observations = 36 cells x 2 equations)
    clustered by cell to obtain the joint cross-equation covariance matrix for
    Wald/t-tests of delta1 - eta1 > 0 and delta2 - eta2 > 0.
    """
    df = load_cells_36() if cells_df is None else cells_df.copy()
    x_cols = ["x", "y", "z", "is_medium", "is_large"]
    design = sm.add_constant(df[x_cols].astype(float), has_constant="add")

    model_a = sm.OLS(df["ln_c_a"].astype(float), design).fit()
    model_l = sm.OLS(df["ln_c_l"].astype(float), design).fit()

    # Stacked SUR-style model with cell-clustered covariance for cross-equation RBTC tests
    n = len(df)
    x_mat = design.to_numpy(dtype=float)
    k = x_mat.shape[1]
    stacked_y = np.concatenate(
        [df["ln_c_a"].to_numpy(dtype=float), df["ln_c_l"].to_numpy(dtype=float)]
    )
    stacked_x = np.zeros((2 * n, 2 * k), dtype=float)
    stacked_x[:n, :k] = x_mat
    stacked_x[n:, k:] = x_mat
    clusters = np.concatenate([np.arange(n), np.arange(n)])

    col_names = [f"a_{c}" for c in design.columns] + [f"l_{c}" for c in design.columns]
    stacked_df = pd.DataFrame(stacked_x, columns=col_names)
    joint_fit = sm.OLS(stacked_y, stacked_df).fit(
        cov_type="cluster", cov_kwds={"groups": clusters}
    )

    t_y = joint_fit.t_test("a_y - l_y = 0")
    t_z = joint_fit.t_test("a_z - l_z = 0")
    wald_joint = joint_fit.wald_test(["a_y - l_y = 0", "a_z - l_z = 0"], scalar=True)

    return StructuralOLSResult(
        params_a={str(k_name): float(v) for k_name, v in model_a.params.items()},
        se_a={str(k_name): float(v) for k_name, v in model_a.bse.items()},
        r2_a=float(model_a.rsquared),
        params_l={str(k_name): float(v) for k_name, v in model_l.params.items()},
        se_l={str(k_name): float(v) for k_name, v in model_l.bse.items()},
        r2_l=float(model_l.rsquared),
        rbtc_delta1_minus_eta1=float(np.asarray(t_y.effect).item()),
        rbtc_se_complexity=float(np.asarray(t_y.sd).item()),
        rbtc_t_complexity=float(np.asarray(t_y.tvalue).item()),
        rbtc_p_complexity=float(np.asarray(t_y.pvalue).item()),
        rbtc_delta2_minus_eta2=float(np.asarray(t_z.effect).item()),
        rbtc_se_skill=float(np.asarray(t_z.sd).item()),
        rbtc_t_skill=float(np.asarray(t_z.tvalue).item()),
        rbtc_p_skill=float(np.asarray(t_z.pvalue).item()),
        rbtc_joint_chi2=float(np.asarray(wald_joint.statistic).item()),
        rbtc_joint_p=float(np.asarray(wald_joint.pvalue).item()),
        n_cells=n,
    )


def estimate_weighted_probit(
    cells_df: pd.DataFrame | None = None,
    include_strata: bool = True,
    threshold: float = 0.35,
    weight_col: str = "workforce_weight",
) -> ProbitResult:
    """Estimate Table 6 weighted probit via statsmodels GLM (Binomial + Probit link)."""
    df = load_cells_36() if cells_df is None else cells_df.copy()
    feature_cols = ["x", "y", "z"]
    if include_strata:
        feature_cols += ["is_medium", "is_large"]

    design = sm.add_constant(df[feature_cols].astype(float), has_constant="add")
    y_cont = df["adoption"].to_numpy(dtype=float)
    weights = df[weight_col].to_numpy(dtype=float)

    glm = sm.GLM(
        y_cont,
        design,
        family=sm.families.Binomial(link=sm.families.links.Probit()),
        freq_weights=weights,
    )
    fit = glm.fit()

    x_mat = design.to_numpy(dtype=float)
    linpred = x_mat @ fit.params.to_numpy(dtype=float)
    pred_probs = np.asarray(fit.predict(design), dtype=float)
    pdf_vals = norm.pdf(linpred)

    ame: dict[str, float] = {}
    w_norm = weights / np.sum(weights)
    for col in feature_cols:
        ame[col] = float(np.sum(w_norm * pdf_vals * float(fit.params[col])))

    y_binary = (y_cont >= threshold).astype(int)
    pred_binary = (pred_probs >= threshold).astype(int)
    auc = compute_roc_auc(y_binary, pred_probs)
    accuracy = float(np.mean(pred_binary == y_binary))

    # McFadden pseudo-R2 against intercept-only weighted probit
    null_fit = sm.GLM(
        y_cont,
        np.ones((len(df), 1), dtype=float),
        family=sm.families.Binomial(link=sm.families.links.Probit()),
        freq_weights=weights,
    ).fit()
    pseudo_r2 = float(1.0 - fit.llf / null_fit.llf) if null_fit.llf != 0 else float("nan")

    return ProbitResult(
        include_strata=include_strata,
        params={str(k_name): float(v) for k_name, v in fit.params.items()},
        se={str(k_name): float(v) for k_name, v in fit.bse.items()},
        ame=ame,
        auc=auc,
        accuracy=accuracy,
        threshold=threshold,
        log_likelihood=float(fit.llf),
        pseudo_r2=pseudo_r2,
        n_cells=len(df),
    )


def estimation_summary_dict(cells_df: pd.DataFrame | None = None) -> dict[str, Any]:
    """Run structural OLS and both probit specifications and return a structured summary."""
    df = load_cells_36() if cells_df is None else cells_df
    ols = estimate_structural_ols(df)
    probit_base = estimate_weighted_probit(df, include_strata=False)
    probit_stratum = estimate_weighted_probit(df, include_strata=True)
    return {
        "ols": ols,
        "probit_base": probit_base,
        "probit_stratum": probit_stratum,
    }
