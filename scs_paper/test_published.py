"""Hand checks of published_analysis.py. Run: pytest scs_paper"""
import math, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).parent))
import published_analysis as pa
import published_data as D


def test_breakeven_spreading():
    r = -0.1395 * 8.9 + 0.1768 * 2.3 + 0.1176 * 2.6
    assert pa.breakeven(pa.PSI)[1] == pytest.approx(10.5 * math.exp(r + 0.0969), rel=1e-9)
    assert pa.breakeven(pa.PSI)[1] == pytest.approx(6.82, abs=.01)


def test_cost_parity_at_breakeven_crew():
    """At m*, manual and automated cost are equal, computed from the cost schedules directly."""
    import numpy as np
    m = pa.breakeven(pa.L0 - pa.A0)
    assert np.exp(pa.L0 + pa.X @ pa.B) * m / 10.5 == pytest.approx(np.exp(pa.A0 + pa.X @ pa.A))


def test_finance():
    crf = .04 / (1 - 1.04 ** -7)
    assert math.exp(pa.PSI - pa.psi(r=.04)) == pytest.approx((3.10 + 6.71 * 7 * crf) / 9.81)
    assert math.exp(pa.PSI - pa.psi(wage=12500)) == pytest.approx(1.36)


def test_output_adjusted_crews():
    c = {(i, b): (lo, hi) for i, b, lo, hi, *_ in D.CREW}
    assert c[(5, "equal output")] == (10 * 8000 / 5000 - 3, 12 * 10000 / 4000 - 2)
    assert c[(7, "equal output")][0] == 5 * 350 / 100 - 1


def test_sections():
    assert sum(D.SECTION.values()) == pytest.approx(100, abs=.05)
    assert 3.0 * .1166 * .2602 == pytest.approx(.091, abs=.001)


def test_noise_cases():
    ids = [1, 2, 3, 5, 7, 9]
    assert pa.noise(ids, [8, 6, 4, 7, 4, 12])["case"] == "iii"
    assert pa.noise(ids, [11, 10, 8, 10, 4, 15])["sigma_bound"] == pytest.approx(.975, abs=.001)
    assert pa.noise(ids, [11, 10, 8, 28, 16.5, 15])["case"] == "i"
