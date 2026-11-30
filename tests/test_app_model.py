"""Streamlit-free unit tests for the interactive explorer counterfactual helper."""

from __future__ import annotations

import math

import numpy as np
import pytest

from scs.app.model import evaluate_app_scenario
from scs.params import PremiumComponents


def test_app_scenario_sliders_scale_costs_and_stay_consistent() -> None:
    base = evaluate_app_scenario(stratum="medium", year=2026, sigma=1.0)
    assert base.delta_wage == pytest.approx(0.0, abs=1e-12)
    assert base.delta_prem == pytest.approx(0.0, abs=1e-12)

    # Raising entry wage by 50% (17,000 -> 25,500 BDT) must scale c_l by 1.5, leave c_a fixed,
    # and strictly increase probit adoption probabilities.
    wage_up = evaluate_app_scenario(
        stratum="medium", year=2026, sigma=1.0, entry_wage_bdt=25_500.0
    )
    np.testing.assert_allclose(wage_up.classified["c_a"], base.classified["c_a"], rtol=1e-12)
    np.testing.assert_allclose(
        wage_up.classified["c_l"], base.classified["c_l"] * 1.5, rtol=1e-12
    )
    assert np.all(wage_up.classified["probit_p"] > base.classified["probit_p"])
    assert wage_up.psi_eff == pytest.approx(base.psi_eff + math.log(1.5), abs=1e-12)

    # Eliminating BD automation premium must lower c_a by 7.50 / 9.81, leave c_l fixed,
    # and keep probit_p, automatable, and psi_eff consistent.
    zero_prem = PremiumComponents(0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    no_prem = evaluate_app_scenario(
        stratum="medium", year=2026, sigma=1.0, premium=zero_prem
    )
    np.testing.assert_allclose(no_prem.classified["c_l"], base.classified["c_l"], rtol=1e-12)
    np.testing.assert_allclose(
        no_prem.classified["c_a"],
        base.classified["c_a"] * math.exp(-no_prem.delta_prem),
        rtol=1e-12,
    )
    assert np.all(no_prem.classified["probit_p"] > base.classified["probit_p"])

    # Linear offset consistency across historical years (e.g. 2023):
    # automatable <-> (probit_p > 0.5) <-> (t_star < year)
    hist = evaluate_app_scenario(
        stratum="medium", year=2023, sigma=1.0, entry_wage_bdt=12_500.0
    )
    auto = hist.classified["automatable"].to_numpy()
    np.testing.assert_array_equal(auto, hist.classified["probit_p"].to_numpy() > 0.5)
    np.testing.assert_array_equal(auto, hist.classified["t_star"].to_numpy() < 2023.0)
    np.testing.assert_allclose(
        np.log(hist.classified["c_l"] / hist.classified["c_a"]),
        hist.psi_eff - hist.classified["R_i"],
        atol=1e-12,
    )
