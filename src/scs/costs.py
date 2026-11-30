"""Cost functions (Eq. 1–3), reference cost aggregation, and premium decomposition."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
import pandas as pd

from scs.params import WAGE_SERIES_BDT, CostParams, ReferenceCosts, StratumName


def automation_reference_cost(
    c_MP: float,
    c_MI: float,
    c_T: float,
    c_RM: float,
    c_HT: float,
    c_EC: float,
    c_MW: float,
    T_bar: float = 18_200.0,
) -> float:
    """Compute hourly automation reference cost:

        c_bar_A = (c_MP + c_MI + c_T) / T_bar + c_RM + c_HT + c_EC + c_MW
    """
    if T_bar <= 0.0:
        raise ValueError("Operating horizon T_bar must be positive.")
    return (c_MP + c_MI + c_T) / T_bar + c_RM + c_HT + c_EC + c_MW


def labour_reference_cost(c_HS: float, c_HL: float, c_HF: float) -> float:
    """Compute hourly labour reference cost: c_bar_L = c_HS + c_HL + c_HF."""
    return c_HS + c_HL + c_HF


def automation_cost(
    x: float | np.ndarray,
    y: float | np.ndarray,
    z: float | np.ndarray,
    c_bar_a: float,
    params: CostParams | None = None,
) -> float | np.ndarray:
    """Task-level automation cost function (Eq. 1):

        c_A(tau, t) = c_bar_A(t) * exp(phi * x + delta1 * y + delta2 * z)
    """
    p = params or CostParams()
    exponent = p.phi * np.asarray(x) + p.delta1 * np.asarray(y) + p.delta2 * np.asarray(z)
    result = c_bar_a * np.exp(exponent)
    return float(result) if np.ndim(result) == 0 else result


def labour_cost(
    x: float | np.ndarray,
    y: float | np.ndarray,
    z: float | np.ndarray,
    c_bar_l: float,
    params: CostParams | None = None,
) -> float | np.ndarray:
    """Task-level manual labour cost function (Eq. 2):

        c_L(tau, t) = c_bar_L(t) * exp(eta0 * x + eta1 * y + eta2 * z)
    """
    p = params or CostParams()
    exponent = p.eta0 * np.asarray(x) + p.eta1 * np.asarray(y) + p.eta2 * np.asarray(z)
    result = c_bar_l * np.exp(exponent)
    return float(result) if np.ndim(result) == 0 else result


def regime_reference_costs(
    params: CostParams | None = None,
    stratum: StratumName = "medium",
    year: int = 2026,
    developed_country: bool = False,
    ref: ReferenceCosts | None = None,
) -> tuple[float, float]:
    """Return (c_bar_A, c_bar_L) for a given stratum, year, and DC counterfactual.

    Keeps ln(c_bar_L / c_bar_A) aligned with :func:`scs.frontier.stratum_offset`:
    - When both ``year`` and ``params.base_year`` are in ``WAGE_SERIES_BDT``,
      adjusts c_bar_L by the statutory entry-wage ratio relative to ``base_year``.
    - Otherwise shifts ln c_bar_L by +real_wage_growth*(t - base_year) and
      ln c_bar_A by -(drift_per_year - real_wage_growth)*(t - base_year) so net
      drift on psi is exact (0.074/yr).
    - When ``ref`` is given, shifts ln c_bar_L by ln(ref.c_bar_L / default.c_bar_L)
      and (unless ``developed_country=True``) ln c_bar_A by
      ln(ref.c_bar_A / default.c_bar_A).
    - ``developed_country=True`` sets the automation shift to
      ln(c_bar_A^DC / default.c_bar_A) regardless of ``ref``.
    """
    p = params or CostParams()
    default_ref = ReferenceCosts()
    ln_a = p.ln_c_bar_a(stratum)
    ln_l = p.ln_c_bar_l(stratum)

    if year in WAGE_SERIES_BDT and p.base_year in WAGE_SERIES_BDT:
        ln_l += math.log(WAGE_SERIES_BDT[year] / WAGE_SERIES_BDT[p.base_year])
    else:
        dt = float(year - p.base_year)
        a_drift = p.drift_per_year - p.real_wage_growth
        ln_l += p.real_wage_growth * dt
        ln_a -= a_drift * dt

    if ref is not None:
        ln_l += math.log(ref.c_bar_L / default_ref.c_bar_L)
        if not developed_country:
            ln_a += math.log(ref.c_bar_A / default_ref.c_bar_A)

    if developed_country:
        c_a_dc = ReferenceCosts.developed_country().c_bar_A
        ln_a += math.log(c_a_dc / default_ref.c_bar_A)

    return math.exp(ln_a), math.exp(ln_l)


def task_costs_for_regime(
    tasks_df: pd.DataFrame,
    params: CostParams | None = None,
    stratum: StratumName = "medium",
    year: int = 2026,
    developed_country: bool = False,
    ref: ReferenceCosts | None = None,
) -> pd.DataFrame:
    """Compute c_A, c_L, and cost ratio for every task under the specified regime."""
    p = params or CostParams()
    c_bar_a, c_bar_l = regime_reference_costs(
        params=p,
        stratum=stratum,
        year=year,
        developed_country=developed_country,
        ref=ref,
    )
    out = tasks_df.copy()
    x = out["x"].to_numpy(dtype=float)
    y = out["y"].to_numpy(dtype=float)
    z = out["z"].to_numpy(dtype=float)
    c_a = automation_cost(x, y, z, c_bar_a, params=p)
    c_l = labour_cost(x, y, z, c_bar_l, params=p)
    out["c_a"] = c_a
    out["c_l"] = c_l
    out["ln_c_a"] = np.log(c_a)
    out["ln_c_l"] = np.log(c_l)
    out["cost_advantage_l_minus_a"] = out["c_l"] - out["c_a"]
    return out


def check_rbtc_condition(params: CostParams | None = None) -> dict[str, Any]:
    """Verify Routine-Biased Technological Change (RBTC) condition (Eq. 3):

        delta1 > eta1  and  delta2 > eta2
    """
    p = params or CostParams()
    diff_complexity = p.delta1 - p.eta1
    diff_skill = p.delta2 - p.eta2
    return {
        "delta1": p.delta1,
        "eta1": p.eta1,
        "delta1_minus_eta1": diff_complexity,
        "delta2": p.delta2,
        "eta2": p.eta2,
        "delta2_minus_eta2": diff_skill,
        "rbtc_holds": bool(diff_complexity > 0.0 and diff_skill > 0.0),
    }


def automation_premium_decomposition(ref: ReferenceCosts | None = None) -> pd.DataFrame:
    """Build the 6-component Bangladesh automation cost premium decomposition table."""
    r = ref or ReferenceCosts()
    dc = ReferenceCosts.developed_country()
    prem = r.premium
    c_a_bd = r.c_bar_A
    c_a_dc = dc.c_bar_A

    descriptions = {
        "c_MP_duty": "Import duty & TTI on capital machinery",
        "c_MI_infra": "Factory floor & 3-phase power infrastructure",
        "c_HT_lit": "Digital literacy & operator training premium",
        "c_T_bd": "Bangladesh transition & commissioning friction",
        "c_EC_gen": "Diesel outage-backup energy surcharge",
        "c_RM_duty": "Spare-parts TTI & customs surcharge",
    }

    rows = []
    for key, val in prem.as_dict().items():
        share_pct = round(100.0 * val / prem.total, 2) if prem.total != 0.0 else 0.0
        rows.append(
            {
                "component": key,
                "description": descriptions[key],
                "usd_per_h": round(val, 4),
                "share_of_premium_pct": share_pct,
                "pct_over_dc": round(100.0 * val / c_a_dc, 2),
                "share_of_bd_cost_pct": round(100.0 * val / c_a_bd, 2),
            }
        )
    rows.append(
        {
            "component": "TOTAL_PREMIUM",
            "description": "Total Bangladesh automation premium over DC baseline",
            "usd_per_h": round(prem.total, 4),
            "share_of_premium_pct": 100.0 if prem.total != 0.0 else 0.0,
            "pct_over_dc": round(prem.pct_of_dc(c_a_dc), 2),
            "share_of_bd_cost_pct": round(prem.pct_of_bd(c_a_bd), 2),
        }
    )
    return pd.DataFrame(rows)


def premium_summary(ref: ReferenceCosts | None = None) -> dict[str, float]:
    """Return scalar summary of the Bangladesh automation cost premium."""
    r = ref or ReferenceCosts()
    dc = ReferenceCosts.developed_country()
    return {
        "c_bar_a_bd": round(r.c_bar_A, 4),
        "c_bar_a_dc": round(dc.c_bar_A, 4),
        "premium_total_usd_per_h": round(r.premium.total, 4),
        "premium_pct_over_dc": round(r.premium.pct_of_dc(dc.c_bar_A), 2),
        "premium_pct_of_bd_cost": round(r.premium.pct_of_bd(r.c_bar_A), 2),
        "c_mp_hourly": round(r.c_mp_hourly, 4),
    }
