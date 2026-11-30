"""Tests for Eq. 11–12 frontier hyperplane, Table 7 R_i targets, psi offsets, and Prop. 2."""

from __future__ import annotations

import math

import numpy as np
import pytest

from scs.frontier import (
    automation_index,
    compute_task_frontier_table,
    frontier_normal,
    frontier_offset,
    psi_projection,
    stratum_offset,
    threshold_time_brentq,
    threshold_time_closed_form,
)
from scs.params import CostParams, ReferenceCosts


def test_table7_ranked_r_i_matches_paper_targets() -> None:
    p = CostParams()
    table = compute_task_frontier_table(params=p, stratum="medium")

    expected_order = [
        ("Auto Fabric Spreading", -0.530),
        ("Buttonholing/Bartacking", -0.499),
        ("RFID Tagging & Packing", -0.393),
        ("Computerized Knitting", -0.187),
        ("CNC Fabric Cutting", -0.101),
        ("CAD Marker Making", -0.098),
        ("Trimming & Pressing", -0.080),
        ("Pocket Welting/Hemming", -0.026),
        ("Laser Denim Washing", 0.282),
        ("AI Vision Quality Check", 0.790),
        ("Multi-Panel 3D Sewing", 1.185),
        ("Custom Draping & Repair", 1.687),
    ]

    assert list(table["name"]) == [name for name, _ in expected_order]
    for actual_r, (name, target_r) in zip(table["R_i"], expected_order, strict=True):
        assert actual_r == pytest.approx(target_r, abs=0.002), f"Mismatch for {name}"


def test_frontier_normal_and_psi_offsets() -> None:
    p = CostParams()
    np.testing.assert_allclose(frontier_normal(p), [-0.1395, 0.1768, 0.1176], atol=1e-6)

    assert stratum_offset("small", 2026, p) == pytest.approx(-0.3311, abs=0.001)
    assert stratum_offset("medium", 2026, p) == pytest.approx(-0.0969, abs=0.001)
    assert stratum_offset("large", 2026, p) == pytest.approx(0.1085, abs=0.001)
    assert stratum_offset("medium", 2023, p) == pytest.approx(-0.4044, abs=0.001)
    assert stratum_offset("medium", 2026, p, developed_country=True) == pytest.approx(
        0.1716, abs=0.001
    )
    assert stratum_offset("medium", 2031, p) == pytest.approx(0.273, abs=0.001)

    assert frontier_offset(4.3215, 4.7607) == pytest.approx(-0.0968, abs=0.001)


def test_proposition2_brentq_matches_closed_form() -> None:
    p = CostParams()
    psi_0 = stratum_offset("medium", 2026, p)

    def psi_linear(t: float) -> float:
        return psi_0 + p.drift_per_year * (t - 2026.0)

    r_test = float(automation_index(8.0, 4.2, 2.5, p))
    t_closed = threshold_time_closed_form(r_test, psi_0=psi_0, drift=p.drift_per_year, t0=2026.0)
    t_root = threshold_time_brentq(r_test, psi_linear)
    assert t_root == pytest.approx(t_closed, abs=1e-8)

    # Non-linear strictly increasing psi(t) also solved cleanly by brentq
    def psi_nonlinear(t: float) -> float:
        dt = t - 2026.0
        return psi_0 + 0.074 * dt + 0.002 * dt * abs(dt) * 0.1

    t_nl = threshold_time_brentq(0.282, psi_nonlinear)
    assert psi_nonlinear(t_nl) == pytest.approx(0.282, abs=1e-8)

    proj = psi_projection([2026, 2031], stratum="medium", params=p)
    assert proj[0] == pytest.approx(-0.0969, abs=0.001)
    assert proj[1] == pytest.approx(0.273, abs=0.001)


def test_stratum_offset_custom_ref_dc_and_base_year_guard() -> None:
    p = CostParams()
    base_ref = ReferenceCosts()
    higher_labour_ref = ReferenceCosts(
        c_HL=base_ref.c_HL * 1.10,
        c_HS=base_ref.c_HS * 1.10,
        c_HF=base_ref.c_HF * 1.10,
    )
    psi_base = stratum_offset("medium", 2026, p)
    psi_shifted = stratum_offset("medium", 2026, p, ref=higher_labour_ref)
    assert psi_shifted - psi_base == pytest.approx(math.log(1.10), abs=1e-9)

    psi_dc_none = stratum_offset("medium", 2026, p, developed_country=True)
    psi_dc_ref = stratum_offset(
        "medium", 2026, p, developed_country=True, ref=ReferenceCosts.developed_country()
    )
    assert psi_dc_none == pytest.approx(0.1716, abs=0.001)
    assert psi_dc_ref == pytest.approx(0.1716, abs=0.001)

    p_custom_base = CostParams(base_year=2025)
    psi_2023_linear = stratum_offset("medium", 2023, p_custom_base, mode="auto")
    assert psi_2023_linear == pytest.approx(
        p_custom_base.psi_base("medium") - 2.0 * p_custom_base.drift_per_year, abs=1e-9
    )
