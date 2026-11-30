"""Streamlit-free counterfactual computation helpers for the interactive SCS explorer."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import pandas as pd

from scs.costs import automation_cost, labour_cost
from scs.decision import probit_adoption_prob
from scs.frontier import classify_tasks, stratum_offset, threshold_time_closed_form
from scs.gender import compute_exposure
from scs.params import (
    BDT_PER_USD,
    WAGE_SERIES_BDT,
    CostParams,
    PremiumComponents,
    ReferenceCosts,
    StratumName,
)
from scs.tasks import load_tasks


@dataclass(frozen=True)
class AppScenarioResult:
    """Outputs of a single factor-price and frontier-offset scenario."""

    ref: ReferenceCosts
    delta_wage: float
    delta_prem: float
    psi_eff: float
    psi_2026_eff: float
    classified: pd.DataFrame
    exposure: dict[str, Any]


def evaluate_app_scenario(
    tasks_df: pd.DataFrame | None = None,
    stratum: StratumName = "medium",
    year: int = 2026,
    sigma: float = 1.0,
    entry_wage_bdt: float = WAGE_SERIES_BDT[2026],
    bdt_per_usd: float = BDT_PER_USD,
    premium: PremiumComponents | None = None,
    params: CostParams | None = None,
) -> AppScenarioResult:
    """Compute slider-adjusted task costs, adoption probabilities, t*, and exposure.

    Uses ``stratum_offset(..., mode="linear")`` so the wage slider controls wages
    directly without double-counting the historical statutory wage step, and scales
    task costs consistently with ``psi_eff``.
    """
    p = params or CostParams()
    prem = premium if premium is not None else PremiumComponents()
    df = load_tasks() if tasks_df is None else tasks_df

    ref = ReferenceCosts.from_factor_prices(
        monthly_wage_bdt=float(entry_wage_bdt),
        bdt_per_usd=float(bdt_per_usd),
        premium=prem,
    )
    default_ref = ReferenceCosts()

    psi_struct = stratum_offset(stratum=stratum, year=year, params=p, mode="linear")
    delta_wage = math.log(float(entry_wage_bdt) / WAGE_SERIES_BDT[2026]) - math.log(
        float(bdt_per_usd) / BDT_PER_USD
    )
    delta_prem = -math.log(ref.c_bar_A / default_ref.c_bar_A)
    psi_eff = psi_struct + delta_wage + delta_prem

    # Compute c_bar_A and c_bar_L under linear drift + slider shifts so
    # ln(c_l / c_a) == psi_eff - R_i identically for every year and slider value.
    dt = float(year - p.base_year)
    a_drift = p.drift_per_year - p.real_wage_growth
    c_bar_a_eff = math.exp(p.ln_c_bar_a(stratum) - a_drift * dt - delta_prem)
    c_bar_l_eff = math.exp(p.ln_c_bar_l(stratum) + p.real_wage_growth * dt + delta_wage)

    x = df["x"].to_numpy(dtype=float)
    y = df["y"].to_numpy(dtype=float)
    z = df["z"].to_numpy(dtype=float)
    c_a = automation_cost(x, y, z, c_bar_a_eff, params=p)
    c_l = labour_cost(x, y, z, c_bar_l_eff, params=p)

    classified = classify_tasks(df, psi=psi_eff, params=p)
    classified["c_a"] = c_a
    classified["c_l"] = c_l
    classified["probit_p"] = probit_adoption_prob(c_a, c_l, sigma=sigma)

    psi_2026_eff = (
        stratum_offset(stratum=stratum, year=p.base_year, params=p, mode="linear")
        + delta_wage
        + delta_prem
    )
    classified["t_star"] = threshold_time_closed_form(
        classified["R_i"].to_numpy(),
        psi_0=psi_2026_eff,
        drift=p.drift_per_year,
        t0=float(p.base_year),
    )
    exposure = compute_exposure(df, psi=psi_eff, params=p)

    return AppScenarioResult(
        ref=ref,
        delta_wage=delta_wage,
        delta_prem=delta_prem,
        psi_eff=psi_eff,
        psi_2026_eff=psi_2026_eff,
        classified=classified,
        exposure=exposure,
    )
