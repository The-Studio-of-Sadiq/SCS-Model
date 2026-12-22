"""Hand-checkable tests for scs_paper/revision_analysis.py and generated outputs."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from PIL import Image
from scipy.stats import norm

from scs_paper import revision_analysis as ra

ROOT_DIR = Path(__file__).resolve().parent.parent
TASKS_CSV = ROOT_DIR / "src" / "scs" / "data" / "tasks.csv"
OUT_DIR = Path(__file__).resolve().parent / "out"
RESULTS_JSON = OUT_DIR / "results.json"


@pytest.fixture(scope="module")
def tasks_df() -> pd.DataFrame:
    return pd.read_csv(TASKS_CSV)


@pytest.fixture(scope="module")
def results() -> dict:
    assert RESULTS_JSON.exists(), "Run scs_paper/revision_analysis.py first to generate results.json"
    return json.loads(RESULTS_JSON.read_text(encoding="utf-8"))


def test_table7_r_values(tasks_df: pd.DataFrame) -> None:
    """Verify exact R_i = X @ (a - b) values and frontier rank order match Table 7."""
    X = tasks_df[["x", "y", "z"]].to_numpy(dtype=float)
    r_vals = X @ ra.N_NORMAL
    ranked = tasks_df.assign(R_i=r_vals).sort_values("R_i").reset_index(drop=True)

    expected = [
        (2, -0.52915),
        (4, -0.49817),
        (6, -0.39233),
        (3, -0.18714),
        (5, -0.10036),
        (1, -0.09800),
        (8, -0.07944),
        (7, -0.02583),
        (9, 0.28220),
        (10, 0.79006),
        (11, 1.18551),
        (12, 1.68738),
    ]
    assert list(ranked["task_id"]) == [tid for tid, _ in expected]
    for actual, (tid, target) in zip(ranked["R_i"], expected, strict=True):
        assert actual == pytest.approx(target, abs=1e-5), f"Task {tid} R_i mismatch"


def test_benchmark_tau0_section_a(tasks_df: pd.DataFrame, results: dict) -> None:
    """Hand-check benchmark task tau0 solves cost equations and R(tau0) identity."""
    sec_a = results["A"]
    tau0 = np.array([sec_a["tau0"]["x0"], sec_a["tau0"]["y0"], sec_a["tau0"]["z0"]], dtype=float)
    assert tau0[0] == pytest.approx(float(tasks_df["x"].mean()), abs=1e-10)
    assert float(ra.LN_A0 + tau0 @ ra.A_SLOPES) == pytest.approx(math.log(9.81), abs=1e-10)
    assert float(ra.LN_L0 + tau0 @ ra.B_SLOPES) == pytest.approx(math.log(9.783), abs=1e-10)

    expected_r_tau0 = (ra.LN_L0 - ra.LN_A0) - math.log(9.783 / 9.81)
    assert sec_a["R_tau0"] == pytest.approx(expected_r_tau0, abs=1e-10)
    assert sec_a["R_tau0_using_published_psi26"] == pytest.approx(
        -0.0969 - math.log(9.783 / 9.81), abs=1e-10
    )


def test_exposure_1554_0621(tasks_df: pd.DataFrame, results: dict) -> None:
    """Hand-check 2026 medium exposure: 6 tasks, 1.554M workers, 0.621M women (4.20M base)."""
    med26 = results["B"]["regimes"]["BD 2026 (Medium)"]
    assert med26["tasks_below"] == 6
    assert med26["task_ids_below"] == [1, 2, 3, 4, 5, 6]
    assert med26["workers_420_m"] == pytest.approx(1.554, abs=1e-3)
    assert med26["women_420_m"] == pytest.approx(0.621, abs=1e-3)

    # Hand-check 3.00M base scaling: 0.37 * 3.00 = 1.110M; women = 0.62097 * (3/4.2)
    assert med26["workers_300_m"] == pytest.approx(1.110, abs=1e-3)
    assert med26["women_300_m"] == pytest.approx(0.62097 * (3.0 / 4.2), abs=1e-4)

    # Hand-check ETI/GIZ (2023) women for tasks {1,2,3,4,5,6}:
    etigiz_share_below = (
        0.025 * 0.2602
        + 0.035 * 0.2602
        + 0.085 * 0.1588
        + 0.065 * 0.6457
        + 0.055 * 0.2602
        + 0.105 * 0.5219
    )
    assert med26["women_etigiz_420_m"] == pytest.approx(etigiz_share_below * 4.20, abs=1e-6)


def test_psi_formulas_and_r4_u1_gives_3_tasks(tasks_df: pd.DataFrame, results: dict) -> None:
    """Verify CRF, psi(r, u), psi(m) formulas and that r=4%, u=1 yields 3 exposed tasks."""
    assert ra.capital_recovery_factor(0.0, 7.0) == pytest.approx(1.0 / 7.0, abs=1e-12)
    crf_4 = 0.04 / (1.0 - 1.04 ** (-7.0))
    assert ra.capital_recovery_factor(0.04, 7.0) == pytest.approx(crf_4, abs=1e-12)

    assert ra.psi_finance_util(0.0, 1.0) == pytest.approx(-0.0969, abs=1e-12)
    psi_r4_u1 = -0.0969 - math.log((9.81 - 6.71 + 6.71 * 7.0 * crf_4 / 1.0) / 9.81)
    assert ra.psi_finance_util(0.04, 1.0) == pytest.approx(psi_r4_u1, abs=1e-12)

    X = tasks_df[["x", "y", "z"]].to_numpy(dtype=float)
    r_vals = X @ ra.N_NORMAL
    assert int(np.sum(r_vals < psi_r4_u1)) == 3

    cell_r4_u1 = [
        c for c in results["G"]["ru_grid"] if c["r"] == pytest.approx(0.04) and c["u"] == pytest.approx(1.0)
    ][0]
    assert cell_r4_u1["tasks_below"] == 3
    assert cell_r4_u1["task_ids_below"] == [2, 4, 6]

    assert ra.psi_station_size(10.5) == pytest.approx(-0.0969, abs=1e-12)
    assert ra.psi_station_size(7.0) == pytest.approx(-0.0969 + math.log(7.0 / 10.5), abs=1e-12)


def test_proposition1_s_monotone_after_crossing(tasks_df: pd.DataFrame, results: dict) -> None:
    """Verify Proposition 1: S(sigma) is strictly decreasing and stays negative past sigma_bar."""
    X = tasks_df[["x", "y", "z"]].to_numpy(dtype=float)
    c_a = np.exp(ra.LN_A0 + X @ ra.A_SLOPES)
    c_l = np.exp(ra.LN_L0 + X @ ra.B_SLOPES)
    d = np.log(c_l) - np.log(c_a)

    def s_fn(sig: float) -> float:
        return float(np.sum(norm.cdf(d / sig) * (c_l - c_a)))

    p26 = results["I"]["y2026"]
    sigma_bar = float(p26["sigma_bar_S_equals_zero"])
    assert s_fn(sigma_bar) == pytest.approx(0.0, abs=1e-8)

    # Check S(sigma) near 0+ equals optimum saving and is strictly decreasing everywhere (and after sigma_bar)
    assert s_fn(1e-4) == pytest.approx(p26["optimum_saving_vs_labour"], abs=1e-6)
    sig_grid = np.linspace(0.05, 8.0, 400)
    s_vals = np.array([s_fn(float(s)) for s in sig_grid])
    assert np.all(np.diff(s_vals) < 0.0)

    post_crossing = sig_grid[sig_grid > sigma_bar]
    s_post = np.array([s_fn(float(s)) for s in post_crossing])
    assert np.all(s_post < 0.0)
    assert np.all(np.diff(s_post) < 0.0)

    # Also check 2031 regime
    p31 = results["I"]["y2031_psi31_exact"]
    assert p31["sigma_bar_S_equals_zero"] > p26["sigma_bar_S_equals_zero"]
    assert p31["S_at_sigma_C"] > 0.0


def test_skill_sign_and_external_stage_and_coupling(results: dict) -> None:
    """Verify key analytical invariants across sections C, D, E, and J."""
    sec_c = results["C"]
    # Bivariate z is negative and significant; multivariate xyz flips z positive in 12/12 LOO draws
    assert sec_c["models"]["z"]["terms"]["z"]["coef"] < 0.0
    assert sec_c["models"]["z"]["terms"]["z"]["p"] < 0.01
    assert sec_c["models"]["xyz"]["terms"]["z"]["coef"] > 0.0
    assert sec_c["loo_skill_coef"]["xyz"]["n_positive"] == 12
    assert sec_c["single_index_f_test"]["p"] < 0.01
    assert sec_c["implied_sigma_from_R"] == pytest.approx(0.9549, abs=1e-3)

    # Section D: exact rank correlations match validation targets
    assert results["D"]["R_vs_adoption"]["spearman_rho"] == pytest.approx(-0.7762, abs=1e-4)
    assert results["D"]["R_vs_historical_rank"]["spearman_rho"] == pytest.approx(0.8531, abs=1e-4)

    # Section E: exact permutation on N=4 gives 1/24 and 2/24 for rho = -1.0
    e_8 = results["E"]["variants"]["{8}"]["blf_decline_per_line"]
    assert e_8["spearman_rho"] == pytest.approx(-1.0, abs=1e-12)
    assert e_8["exact_p_one_sided_negative"] == pytest.approx(1.0 / 24.0, abs=1e-12)
    assert e_8["exact_p_two_sided"] == pytest.approx(2.0 / 24.0, abs=1e-12)

    # Section J: 0 coupled DP switches in all strata
    assert results["J"]["any_decision_differs_from_uncoupled"] is False


def test_outputs_wording_and_figure_geometry() -> None:
    """Verify no 'confidence interval' wording and all 6 figures are 6.3 in @ 300 dpi."""
    raw_text = RESULTS_JSON.read_text(encoding="utf-8").lower()
    assert "confidence interval" not in raw_text

    expected_figs = [
        "fig1_task_space_yz.png",
        "fig2_frontier_sensitivity.png",
        "fig3_premium_and_waterfall.png",
        "fig4_gender_sensitivity.png",
        "fig5_heatmap_r_u.png",
        "fig6_stage_blf_scatter.png",
    ]
    for fname in expected_figs:
        fpath = OUT_DIR / fname
        assert fpath.exists(), f"Missing figure {fname}"
        with Image.open(fpath) as im:
            w, _ = im.size
            dpi = im.info.get("dpi", (0, 0))
            assert w == 1890, f"{fname} width {w} != 1890 (6.3 in * 300 dpi)"
            assert dpi[0] == pytest.approx(300.0, abs=0.5)
            assert dpi[1] == pytest.approx(300.0, abs=0.5)
