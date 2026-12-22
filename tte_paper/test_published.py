"""Checks for tte_published.py. Run from this folder: python -m pytest test_published.py"""
import re
from pathlib import Path

import numpy as np
import pytest

import tte_published as P

F, STAGE, WB, AUTO = P.fits()
TEXT = (Path(__file__).parent / "TTE_paper_v4.md").read_text(encoding="utf-8")


def test_inputs_are_published_figures():
    assert {i: v[3] for i, v in P.D.IFACTORY.items()} == {5: 32, 6: 26, 10: 12}
    assert WB == {"Design": .27, "Cutting": .15, "Finishing": .07, "Sewing": .89} and AUTO["Sewing"] == .09


def test_no_slope_is_identified():
    assert all(f["slope_ci"][0] < 0 < f["slope_ci"][1] for f in F.values())


def test_response_starts_at_published_value_and_matches_ode():
    s = F["iFactory, industry average"]["s"]
    assert P.response(.32, s, 0) == pytest.approx(.32)
    from scipy.integrate import solve_ivp
    th = np.log(.32 / .68)
    y = solve_ivp(lambda t, y: th + P.STEP / s - y, (0, 3), [th], rtol=1e-10, atol=1e-12).y[0, -1]
    assert P.response(.32, s, 3) == pytest.approx(P.expit(y), abs=1e-7)


def test_model_offset_is_not_rejected():
    assert min(f["p_no_gap"] for f in F.values()) > .25


def test_offsets_follow_wage_ratio():
    assert P.PSI[2023] == pytest.approx(-.4044, abs=1e-4) and P.PSI[2018] == pytest.approx(-.8507, abs=1e-4)


def test_withdrawn_results_do_not_return():
    for old in ("1.16 million", "2.70 million", "96% of", "0.535", "2.253"):
        assert old not in TEXT


def test_figures_exist():
    figs = re.findall(r"\((out_v4/[^)]+)\)", TEXT)
    assert len(figs) == 5 and all((Path(__file__).parent / f).exists() for f in figs)
