"""Tests for sequential task coupling (Eq. 15) and Bellman DP (Eq. 16)."""

from __future__ import annotations

import numpy as np
import pytest

from scs.coupling import (
    evaluate_coupled_cost,
    solve_bellman_dp,
    solve_brute_force,
    solve_rmg_stage_chain,
    solve_rmg_task_chain,
)


def test_bellman_dp_matches_brute_force_on_random_instances() -> None:
    rng = np.random.default_rng(12345)
    for n in (3, 5, 7, 9):
        for _ in range(8):
            c_a = rng.uniform(2.0, 12.0, size=n)
            c_l = rng.uniform(2.0, 12.0, size=n)
            kappa = rng.uniform(-0.35, 0.35, size=n - 1)

            dp_res = solve_bellman_dp(c_a, c_l, kappa)
            bf_d, bf_cost = solve_brute_force(c_a, c_l, kappa)

            assert dp_res.total_cost == pytest.approx(bf_cost, rel=1e-10, abs=1e-10)
            np.testing.assert_array_equal(dp_res.decisions, bf_d)
            assert evaluate_coupled_cost(dp_res.decisions, c_a, c_l, kappa) == pytest.approx(
                bf_cost, rel=1e-10
            )
            assert dp_res.total_cost <= dp_res.independent_cost_evaluated_coupled + 1e-10


def test_coupling_can_flip_independent_decision() -> None:
    # Task 0 slightly favours manual independently (c_A=5.2 > c_L=5.0),
    # but positive downstream coupling kappa_0=+0.50 on c_L_1=10.0 makes automating task 0 optimal
    # if task 1 stays manual (saving 0.50*10.0=5.0 vs extra 0.2). Wait: if task 1 stays manual,
    # D_0=1 raises c_L_1! Negative kappa_0=-0.30 encourages automating task 0 to reduce c_L_1.
    c_a = np.array([5.2, 14.0])
    c_l = np.array([5.0, 10.0])
    kappa = np.array([-0.30])
    res = solve_bellman_dp(c_a, c_l, kappa)
    assert res.independent_decisions.tolist() == [0, 0]
    assert res.decisions.tolist() == [1, 0]
    assert res.switched_indices == [0]
    assert res.total_cost == pytest.approx(5.2 + 7.0)


def test_rmg_chains_verify_against_brute_force() -> None:
    stage_df, stage_res = solve_rmg_stage_chain(stratum="medium", year=2026)
    assert len(stage_df) == 5
    bf_d, bf_cost = solve_brute_force(
        stage_df["c_a_stage"].to_numpy(),
        stage_df["c_l_stage"].to_numpy(),
        stage_df["kappa_to_next"].iloc[:-1].to_numpy(),
    )
    assert stage_res.total_cost == pytest.approx(bf_cost, abs=1e-8)
    np.testing.assert_array_equal(stage_res.decisions, bf_d)

    task_df, task_res = solve_rmg_task_chain(stratum="medium", year=2026)
    assert len(task_df) == 12
    bf_td, bf_tcost = solve_brute_force(
        task_df["c_a"].to_numpy(),
        task_df["c_l"].to_numpy(),
        task_df["kappa_to_next"].iloc[:-1].to_numpy(),
    )
    assert task_res.total_cost == pytest.approx(bf_tcost, abs=1e-8)
    np.testing.assert_array_equal(task_res.decisions, bf_td)
