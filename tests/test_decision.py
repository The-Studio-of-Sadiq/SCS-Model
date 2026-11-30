"""Tests for probit decisions, Eq. 7–8 cost aggregations, and Proposition 1."""

from __future__ import annotations

import numpy as np
import pytest

from scs.costs import task_costs_for_regime
from scs.decision import (
    automation_intensity,
    check_proposition_1,
    deterministic_decision,
    expected_cost,
    labour_demand,
    probit_adoption_prob,
    probit_from_coords,
    realised_cost,
)
from scs.params import CostParams
from scs.tasks import load_tasks


def test_probit_converges_to_deterministic_as_sigma_to_zero() -> None:
    ca = np.array([3.5, 5.0, 2.0, 8.2, 4.1])
    cl = np.array([4.0, 4.5, 3.0, 6.0, 4.15])
    det = deterministic_decision(ca, cl)

    p_zero = probit_adoption_prob(ca, cl, sigma=0.0)
    np.testing.assert_array_equal(p_zero, det.astype(float))

    p_tiny = probit_adoption_prob(ca, cl, sigma=1e-4)
    np.testing.assert_allclose(p_tiny, det.astype(float), atol=1e-12)


def test_probit_from_coords_matches_cost_ratio() -> None:
    p = CostParams()
    tasks = load_tasks()
    x = tasks["x"].to_numpy()
    y = tasks["y"].to_numpy()
    z = tasks["z"].to_numpy()

    costs = task_costs_for_regime(tasks, params=p, stratum="medium", year=2026)
    p_costs = probit_adoption_prob(costs["c_a"].to_numpy(), costs["c_l"].to_numpy(), sigma=1.0)
    p_coords = probit_from_coords(x, y, z, params=p, stratum="medium", sigma=1.0)
    np.testing.assert_allclose(p_coords, p_costs, atol=1e-10)


def test_eq7_eq8_intensity_labour_and_proposition_1() -> None:
    tasks = load_tasks()
    costs = task_costs_for_regime(tasks, params=CostParams(), stratum="medium", year=2026)
    ca = costs["c_a"].to_numpy()
    cl = costs["c_l"].to_numpy()

    det = deterministic_decision(ca, cl)
    assert realised_cost(ca, cl, det) <= expected_cost(ca, cl, probit_adoption_prob(ca, cl, 1.0))
    assert 0.0 <= automation_intensity(det) <= 1.0

    workforce = tasks["workforce_share"].to_numpy() * 4.20
    assert labour_demand(det, workforce) == pytest.approx(float(np.sum((1 - det) * workforce)))

    prop1 = check_proposition_1(ca, cl, sigma=0.8, sigma_larger=1.6)
    assert prop1["holds"] is True
    assert prop1["c_star"] <= prop1["e_sigma"] <= prop1["c_midpoint"]
    assert prop1["e_sigma"] <= prop1["e_sigma_larger"]


def test_invalid_inputs_raise() -> None:
    with pytest.raises(ValueError):
        probit_adoption_prob(2.0, 3.0, sigma=-0.1)
    with pytest.raises(ValueError):
        probit_adoption_prob(0.0, 3.0, sigma=1.0)
