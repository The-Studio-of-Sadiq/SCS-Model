"""Tests for Eq. 1–3 cost functions and Bangladesh automation premium decomposition."""

from __future__ import annotations

import math

import numpy as np
import pytest

from scs.costs import (
    automation_cost,
    automation_premium_decomposition,
    automation_reference_cost,
    check_rbtc_condition,
    labour_cost,
    labour_reference_cost,
    premium_summary,
    regime_reference_costs,
    task_costs_for_regime,
)
from scs.params import CostParams, ReferenceCosts
from scs.tasks import load_tasks


def test_reference_cost_formulas() -> None:
    c_a = automation_reference_cost(
        c_MP=109_018.0,
        c_MI=13_104.0,
        c_T=8_190.0,
        c_RM=0.72,
        c_HT=0.85,
        c_EC=0.64,
        c_MW=0.44,
        T_bar=18_200.0,
    )
    assert c_a == pytest.approx(9.81, abs=1e-6)
    assert labour_reference_cost(1.92, 6.9878, 0.8751) == pytest.approx(9.7829, abs=1e-4)

    with pytest.raises(ValueError):
        automation_reference_cost(1, 1, 1, 1, 1, 1, 1, T_bar=0.0)


def test_eq1_eq2_and_regime_consistency() -> None:
    p = CostParams()
    ca = automation_cost(8.0, 4.0, 3.0, c_bar_a=4.7607, params=p)
    cl = labour_cost(8.0, 4.0, 3.0, c_bar_l=4.3215, params=p)
    assert isinstance(ca, float)
    assert isinstance(cl, float)
    assert ca == pytest.approx(4.7607 * math.exp(-0.0767 * 8 + 0.2073 * 4 + 0.1788 * 3))
    assert cl == pytest.approx(4.3215 * math.exp(0.0628 * 8 + 0.0305 * 4 + 0.0612 * 3))

    tasks = load_tasks()
    reg = task_costs_for_regime(tasks, params=p, stratum="medium", year=2026)
    assert len(reg) == 12
    assert np.all(reg["c_a"] > 0.0)
    assert np.all(reg["c_l"] > 0.0)


def test_rbtc_and_premium_targets() -> None:
    rbtc = check_rbtc_condition(CostParams())
    assert rbtc["rbtc_holds"] is True
    assert rbtc["delta1_minus_eta1"] == pytest.approx(0.1768, abs=1e-4)
    assert rbtc["delta2_minus_eta2"] == pytest.approx(0.1176, abs=1e-4)

    summary = premium_summary(ReferenceCosts())
    assert summary["premium_total_usd_per_h"] == pytest.approx(2.31, abs=1e-4)
    assert summary["premium_pct_over_dc"] == pytest.approx(30.8, abs=0.05)

    prem_df = automation_premium_decomposition()
    assert len(prem_df) == 7
    total_row = prem_df[prem_df["component"] == "TOTAL_PREMIUM"].iloc[0]
    assert total_row["usd_per_h"] == pytest.approx(2.31, abs=1e-4)
    assert total_row["pct_over_dc"] == pytest.approx(30.8, abs=0.05)


def test_zero_premium_decomposition_and_regime_ref_guard() -> None:
    dc_ref = ReferenceCosts.developed_country()
    zero_df = automation_premium_decomposition(dc_ref)
    assert len(zero_df) == 7
    assert (zero_df["share_of_premium_pct"] == 0.0).all()
    assert (zero_df["usd_per_h"] == 0.0).all()

    p = CostParams()
    base_ref = ReferenceCosts()
    higher_wage_ref = ReferenceCosts(
        c_HL=base_ref.c_HL * 1.10,
        c_HS=base_ref.c_HS * 1.10,
        c_HF=base_ref.c_HF * 1.10,
    )
    ca_base, cl_base = regime_reference_costs(params=p, stratum="medium", year=2026)
    ca_ref, cl_ref = regime_reference_costs(
        params=p, stratum="medium", year=2026, ref=higher_wage_ref
    )
    assert ca_ref == pytest.approx(ca_base, rel=1e-9)
    assert cl_ref == pytest.approx(cl_base * 1.10, rel=1e-9)

    ca_dc_plain, cl_dc_plain = regime_reference_costs(
        params=p, stratum="medium", year=2026, developed_country=True
    )
    ca_dc_with_dc_ref, cl_dc_with_dc_ref = regime_reference_costs(
        params=p, stratum="medium", year=2026, developed_country=True, ref=dc_ref
    )
    assert ca_dc_with_dc_ref == pytest.approx(ca_dc_plain, rel=1e-9)
    assert cl_dc_with_dc_ref == pytest.approx(cl_dc_plain, rel=1e-9)

    # Custom base_year outside WAGE_SERIES_BDT falls back to linear drift without KeyError
    p_custom_base = CostParams(base_year=2025)
    ca_2023, cl_2023 = regime_reference_costs(params=p_custom_base, stratum="medium", year=2023)
    assert ca_2023 > 0.0
    assert cl_2023 > 0.0
