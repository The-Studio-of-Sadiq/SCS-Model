"""Tests for Table 8 workforce/gender exposure and Table 9 policy counterfactuals."""

from __future__ import annotations

import pytest

from scs.gender import exposure_by_regime, exposure_by_stratum
from scs.policy import (
    delta_psi_automation_cost,
    delta_psi_labour_cost,
    simulate_policy_levers,
)


def test_table8_exposure_targets() -> None:
    df = exposure_by_regime().set_index("regime")

    r23 = df.loc["BD 2023 (Medium)"]
    assert r23["tasks_exposed"] == 2
    assert r23["workers_exposed_m"] == pytest.approx(0.420, abs=0.002)
    assert r23["women_exposed_m"] == pytest.approx(0.191, abs=0.002)

    r26 = df.loc["BD 2026 (Medium)"]
    assert r26["tasks_exposed"] == 6
    assert r26["workers_exposed_m"] == pytest.approx(1.554, abs=0.002)
    assert r26["women_exposed_m"] == pytest.approx(0.621, abs=0.002)

    r31 = df.loc["BD 2031 Projection (Medium)"]
    assert r31["tasks_exposed"] == 8
    assert r31["workers_exposed_m"] == pytest.approx(2.436, abs=0.002)
    assert r31["women_exposed_m"] == pytest.approx(1.233, abs=0.002)

    rdc = df.loc["DC Counterfactual 2026"]
    assert rdc["tasks_exposed"] == 8
    assert rdc["workers_exposed_m"] == pytest.approx(2.436, abs=0.002)
    assert rdc["women_exposed_m"] == pytest.approx(1.233, abs=0.002)

    strat_df = exposure_by_stratum(year=2026)
    assert list(strat_df["stratum"]) == ["small", "medium", "large"]
    assert strat_df["tasks_exposed"].is_monotonic_increasing


def test_table9_policy_delta_psi_targets() -> None:
    assert delta_psi_labour_cost(0.36) == pytest.approx(0.3075, abs=0.001)
    assert delta_psi_automation_cost(-1.00, c_bar_a=9.81) == pytest.approx(0.1075, abs=0.001)
    assert delta_psi_automation_cost(-0.24, c_bar_a=9.81) == pytest.approx(0.0248, abs=0.001)
    assert delta_psi_automation_cost(0.599, c_bar_a=9.81) == pytest.approx(-0.0593, abs=0.001)

    pol = simulate_policy_levers().set_index("lever")
    assert pol.loc["Wage hike (+36% c_bar_L)", "delta_psi"] == pytest.approx(0.3075, abs=0.001)
    assert pol.loc["Full duty/TTI exemption (-$1.00/h)", "delta_psi"] == pytest.approx(
        0.1075, abs=0.001
    )
    assert pol.loc["Grid/BESS replaces diesel (-$0.24/h)", "delta_psi"] == pytest.approx(
        0.0248, abs=0.001
    )
    assert pol.loc["Machine-purchase surcharge (+10% c_MP)", "delta_psi"] == pytest.approx(
        -0.0593, abs=0.001
    )
