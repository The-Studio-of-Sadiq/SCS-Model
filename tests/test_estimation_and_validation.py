"""Tests for empirical Spearman validation, structural OLS + RBTC tests, and probit."""

from __future__ import annotations

import numpy as np
import pytest

from scs.estimation import (
    compute_roc_auc,
    estimate_structural_ols,
    estimate_weighted_probit,
)
from scs.tasks import load_cells_36
from scs.validation import spearman_validation, validation_table


def test_spearman_validation_matches_paper_targets() -> None:
    res = spearman_validation()
    assert res["spearman_historical_rho"] == pytest.approx(0.8531, abs=0.01)
    assert res["spearman_historical_p"] == pytest.approx(0.0004, abs=0.001)
    assert res["spearman_inverse_adoption_rho"] == pytest.approx(0.7762, abs=0.01)
    assert res["spearman_inverse_adoption_p"] == pytest.approx(0.0030, abs=0.002)

    tbl = validation_table()
    assert len(tbl) == 2


def test_reconstructed_36_cells_properties() -> None:
    cells = load_cells_36()
    assert len(cells) == 36
    assert cells["adoption"].min() >= 0.02
    assert cells["adoption"].max() <= 0.92
    assert cells["adoption"].mean() == pytest.approx(0.401, abs=0.02)
    assert cells["adoption"].std() == pytest.approx(0.268, abs=0.02)

    # Small < medium < large adoption for every task
    piv = cells.pivot(index="task_id", columns="stratum", values="adoption")
    assert np.all(piv["small"] <= piv["medium"])
    assert np.all(piv["medium"] <= piv["large"])


def test_structural_ols_and_rbtc_wald_test() -> None:
    ols = estimate_structural_ols()
    assert ols.n_cells == 36
    assert ols.r2_a > 0.99
    assert ols.r2_l > 0.95
    assert ols.params_a["y"] == pytest.approx(0.2073, abs=0.02)
    assert ols.params_a["z"] == pytest.approx(0.1788, abs=0.02)
    assert ols.params_l["y"] == pytest.approx(0.0305, abs=0.02)
    assert ols.params_l["z"] == pytest.approx(0.0612, abs=0.02)

    assert ols.rbtc_delta1_minus_eta1 > 0.0
    assert ols.rbtc_delta2_minus_eta2 > 0.0
    assert ols.rbtc_p_complexity < 1e-4
    assert ols.rbtc_p_skill < 1e-4
    assert ols.rbtc_joint_p < 1e-6


def test_weighted_probit_and_roc_auc() -> None:
    assert compute_roc_auc([0, 0, 1, 1], [0.1, 0.4, 0.35, 0.8]) == pytest.approx(0.75)

    base = estimate_weighted_probit(include_strata=False)
    strat = estimate_weighted_probit(include_strata=True)

    assert base.auc >= 0.85
    assert base.accuracy >= 0.75
    assert strat.auc >= base.auc
    assert strat.accuracy >= base.accuracy
    assert strat.params["y"] < 0.0
    assert strat.params["is_large"] > strat.params["is_medium"] > 0.0
    assert strat.ame["y"] < 0.0
