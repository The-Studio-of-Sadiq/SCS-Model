"""Tests for parameter dataclasses, calibration metadata, and task inventory loaders."""

from __future__ import annotations

import math

import pytest

from scs.params import (
    STRATA,
    WORKFORCE_FEMALE_M,
    WORKFORCE_TOTAL_M,
    CostParams,
    PremiumComponents,
    ReferenceCosts,
)
from scs.tasks import Task, load_calibration, load_cells_36, load_task_objects, load_tasks


def test_strata_constants() -> None:
    assert STRATA["small"].automation_cost_multiplier == pytest.approx(1.18)
    assert STRATA["medium"].automation_cost_multiplier == pytest.approx(1.00)
    assert STRATA["large"].automation_cost_multiplier == pytest.approx(0.86)
    assert STRATA["large"].wage_multiplier == pytest.approx(1.06)
    assert STRATA["small"].female_share == pytest.approx(0.6123)
    assert STRATA["medium"].female_share == pytest.approx(0.5607)
    assert STRATA["large"].female_share == pytest.approx(0.5205)


def test_reference_costs_and_premium() -> None:
    ref = ReferenceCosts()
    dc = ReferenceCosts.developed_country()
    prem = PremiumComponents()

    assert ref.c_bar_A == pytest.approx(9.81, abs=1e-4)
    assert dc.c_bar_A == pytest.approx(7.50, abs=1e-4)
    assert prem.total == pytest.approx(2.31, abs=1e-4)
    assert prem.pct_of_dc(dc.c_bar_A) == pytest.approx(30.8, abs=0.05)
    assert prem.pct_of_bd(ref.c_bar_A) == pytest.approx(23.547, abs=0.1)
    assert ref.c_mp_hourly == pytest.approx(5.99, abs=1e-4)


def test_reference_costs_from_factor_prices() -> None:
    ref = ReferenceCosts.from_factor_prices()
    assert ref.c_bar_A == pytest.approx(9.81, abs=1e-4)
    expected_cl = (17_000.0 / 208.0 / 122.81) * 10.5 * 1.40
    assert ref.c_bar_L == pytest.approx(expected_cl, rel=1e-6)


def test_cost_params_normal_and_rbtc() -> None:
    p = CostParams()
    assert p.normal_vector == pytest.approx((-0.1395, 0.1768, 0.1176), abs=1e-4)
    assert p.satisfies_rbtc is True
    b0, b1, b2, b3 = p.probit_betas("medium", sigma=1.0)
    assert b0 == pytest.approx(p.psi_base("medium"), abs=1e-6)
    assert b1 == pytest.approx(0.0628 - (-0.0767), abs=1e-6)
    assert b2 == pytest.approx(0.0305 - 0.2073, abs=1e-6)
    assert b3 == pytest.approx(0.0612 - 0.1788, abs=1e-6)


def test_task_validation_and_loaders() -> None:
    with pytest.raises(ValueError):
        Task(1, "Bad", "Cutting", 11.0, 2.0, 3.0, "Grade2", 20000, 0.5, 0.5, 0.1, 1, "src")

    df = load_tasks()
    objs = load_task_objects()
    cal = load_calibration()
    cells = load_cells_36()

    assert len(df) == 12
    assert len(objs) == 12
    assert len(cells) == 36
    assert df["workforce_share"].sum() == pytest.approx(1.0, abs=1e-6)
    women_m = float((df["workforce_share"] * df["female_share"]).sum()) * WORKFORCE_TOTAL_M
    assert math.isclose(women_m, WORKFORCE_FEMALE_M, abs_tol=0.002)
    assert len(cal["sources"]) == 10


def test_author_estimates_are_not_attributed_to_published_sources() -> None:
    for text in load_tasks()["source_citation"]:
        assert "authors' estimates with no published source" in text
        for source in ("iFactory", "ETI", "MiB", "BRAC"):
            assert source not in text
