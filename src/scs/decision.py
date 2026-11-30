"""Firm-level automation decision rules, cost aggregations (Eq. 7–8), and Proposition 1."""

from __future__ import annotations

from typing import Any

import numpy as np
from scipy.stats import norm

from scs.costs import automation_cost, labour_cost
from scs.params import CostParams, StratumName


def probit_adoption_prob(
    c_a: float | np.ndarray,
    c_l: float | np.ndarray,
    sigma: float = 1.0,
) -> float | np.ndarray:
    """Probit adoption probability P(D = 1) = Phi([ln c_L - ln c_A] / sigma).

    When ``sigma == 0``, returns the deterministic indicator 1[c_A < c_L].
    """
    if sigma < 0.0:
        raise ValueError("Noise scale sigma must be non-negative.")

    c_a_arr = np.asarray(c_a, dtype=float)
    c_l_arr = np.asarray(c_l, dtype=float)
    if np.any(c_a_arr <= 0.0) or np.any(c_l_arr <= 0.0):
        raise ValueError("Costs c_a and c_l must be strictly positive.")

    if sigma == 0.0:
        res = (c_a_arr < c_l_arr).astype(float)
    else:
        z = (np.log(c_l_arr) - np.log(c_a_arr)) / sigma
        res = norm.cdf(z)
    return float(res) if np.ndim(res) == 0 else res


def probit_from_coords(
    x: float | np.ndarray,
    y: float | np.ndarray,
    z: float | np.ndarray,
    params: CostParams | None = None,
    stratum: StratumName = "medium",
    sigma: float | None = None,
) -> float | np.ndarray:
    """Probit adoption probability via linear index beta0 + beta1*x + beta2*y + beta3*z."""
    p = params or CostParams()
    s = p.sigma if sigma is None else sigma
    if s < 0.0:
        raise ValueError("Noise scale sigma must be non-negative.")
    if s == 0.0:
        c_a = automation_cost(x, y, z, p.c_bar_a(stratum), params=p)
        c_l = labour_cost(x, y, z, p.c_bar_l(stratum), params=p)
        return deterministic_decision(c_a, c_l).astype(float) if np.ndim(c_a) else float(c_a < c_l)

    b0, b1, b2, b3 = p.probit_betas(stratum=stratum, sigma=s)
    idx = b0 + b1 * np.asarray(x) + b2 * np.asarray(y) + b3 * np.asarray(z)
    res = norm.cdf(idx)
    return float(res) if np.ndim(res) == 0 else res


def deterministic_decision(
    c_a: float | np.ndarray,
    c_l: float | np.ndarray,
) -> int | np.ndarray:
    """Zero-noise deterministic adoption rule D_i = 1[c_A(tau_i) < c_L(tau_i)]."""
    c_a_arr = np.asarray(c_a, dtype=float)
    c_l_arr = np.asarray(c_l, dtype=float)
    res = (c_a_arr < c_l_arr).astype(int)
    return int(res) if np.ndim(res) == 0 else res


def realised_cost(
    c_a: np.ndarray | list[float],
    c_l: np.ndarray | list[float],
    decisions: np.ndarray | list[int],
) -> float:
    """Realised total cost (Eq. 7): C_T = sum_i [D_i * c_A_i + (1 - D_i) * c_L_i]."""
    ca = np.asarray(c_a, dtype=float)
    cl = np.asarray(c_l, dtype=float)
    d = np.asarray(decisions, dtype=float)
    return float(np.sum(d * ca + (1.0 - d) * cl))


def expected_cost(
    c_a: np.ndarray | list[float],
    c_l: np.ndarray | list[float],
    probs: np.ndarray | list[float],
) -> float:
    """Expected total cost under probit adoption (Eq. 8):
    sum_i [P_i * c_A_i + (1 - P_i) * c_L_i].
    """
    ca = np.asarray(c_a, dtype=float)
    cl = np.asarray(c_l, dtype=float)
    pr = np.asarray(probs, dtype=float)
    return float(np.sum(pr * ca + (1.0 - pr) * cl))


def automation_intensity(decisions: np.ndarray | list[int]) -> float:
    """Firm-level automation intensity A_f = (1 / N) * sum_i D_i."""
    d = np.asarray(decisions, dtype=float)
    if d.size == 0:
        raise ValueError("decisions must not be empty.")
    return float(np.mean(d))


def labour_demand(
    decisions: np.ndarray | list[int],
    task_labour: np.ndarray | list[float],
) -> float:
    """Remaining labour demand L_f = sum_i (1 - D_i) * l_i."""
    d = np.asarray(decisions, dtype=float)
    l_vec = np.asarray(task_labour, dtype=float)
    return float(np.sum((1.0 - d) * l_vec))


def check_proposition_1(
    c_a: np.ndarray | list[float],
    c_l: np.ndarray | list[float],
    sigma: float = 1.0,
    sigma_larger: float = 2.0,
) -> dict[str, Any]:
    """Verify Proposition 1 cost-optimality and monotonicity bounds.

    Let C_T* be the deterministic optimal cost, E[C_T(sigma)] be expected cost
    under probit noise sigma, and C_T^auto / C_T^manual be extreme regimes.
    Then:
      1. C_T* <= E[C_T(sigma)] <= 0.5 * (C_T^auto + C_T^manual)
      2. C_T* <= min(C_T^auto, C_T^manual)
      3. E[C_T(sigma)] <= E[C_T(sigma_larger)] for 0 < sigma <= sigma_larger
    """
    ca = np.asarray(c_a, dtype=float)
    cl = np.asarray(c_l, dtype=float)

    d_star = deterministic_decision(ca, cl)
    c_star = realised_cost(ca, cl, d_star)
    c_auto = float(np.sum(ca))
    c_manual = float(np.sum(cl))
    c_midpoint = 0.5 * (c_auto + c_manual)

    p_sig = probit_adoption_prob(ca, cl, sigma=sigma)
    e_sig = expected_cost(ca, cl, p_sig)

    p_big = probit_adoption_prob(ca, cl, sigma=sigma_larger)
    e_big = expected_cost(ca, cl, p_big)

    tol = 1e-10
    holds = (
        (c_star <= e_sig + tol)
        and (e_sig <= c_midpoint + tol)
        and (c_star <= c_manual + tol)
        and (c_star <= c_auto + tol)
        and (e_sig <= e_big + tol)
    )
    return {
        "c_star": c_star,
        "e_sigma": e_sig,
        "e_sigma_larger": e_big,
        "c_auto": c_auto,
        "c_manual": c_manual,
        "c_midpoint": c_midpoint,
        "holds": bool(holds),
    }
