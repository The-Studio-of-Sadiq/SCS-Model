"""Policy lever counterfactuals (Table 9) and frontier shift calculations."""

from __future__ import annotations

import math
from dataclasses import dataclass

import pandas as pd

from scs.frontier import stratum_offset
from scs.gender import compute_exposure
from scs.params import CostParams, ReferenceCosts, StratumName
from scs.tasks import load_tasks


def delta_psi_automation_cost(delta_c_a: float, c_bar_a: float = 9.81) -> float:
    """Frontier shift from an absolute change in automation reference cost (USD/h):

        Delta psi = -ln(1 + Delta c_bar_A / c_bar_A)
    """
    ratio = 1.0 + delta_c_a / c_bar_a
    if ratio <= 0.0:
        raise ValueError("Resulting automation cost must remain strictly positive.")
    return -math.log(ratio)


def delta_psi_labour_cost(pct_change: float) -> float:
    """Frontier shift from a proportional change in labour reference cost:

        Delta psi = +ln(1 + Delta c_bar_L / c_bar_L)
    """
    if 1.0 + pct_change <= 0.0:
        raise ValueError("Resulting labour cost must remain strictly positive.")
    return math.log(1.0 + pct_change)


@dataclass(frozen=True)
class PolicyLever:
    """Definition of a single policy lever affecting either c_bar_L or c_bar_A."""

    name: str
    category: str
    delta_psi: float
    description: str


def default_policy_levers(ref: ReferenceCosts | None = None) -> list[PolicyLever]:
    """Return Table 9 policy levers computed from benchmark reference costs."""
    r = ref or ReferenceCosts()
    c_a = r.c_bar_A
    duty_total = -(r.premium.c_MP_duty + r.premium.c_RM_duty)  # -1.00 USD/h
    diesel_total = -r.premium.c_EC_gen  # -0.24 USD/h
    c_mp_surcharge = 0.10 * r.c_mp_hourly  # +10% of 5.99 = +0.599 USD/h

    return [
        PolicyLever(
            name="Wage hike (+36% c_bar_L)",
            category="Labour cost",
            delta_psi=delta_psi_labour_cost(0.36),
            description="Statutory minimum-wage / labour-cost increase of +36%",
        ),
        PolicyLever(
            name="Full duty/TTI exemption (-$1.00/h)",
            category="Trade & tax",
            delta_psi=delta_psi_automation_cost(duty_total, c_bar_a=c_a),
            description="Remove capital machinery ($0.78/h) & spare-parts ($0.22/h) TTI",
        ),
        PolicyLever(
            name="Grid/BESS replaces diesel (-$0.24/h)",
            category="Energy",
            delta_psi=delta_psi_automation_cost(diesel_total, c_bar_a=c_a),
            description="Eliminate outage-backup diesel generation surcharge",
        ),
        PolicyLever(
            name="Machine-purchase surcharge (+10% c_MP)",
            category="Capital cost",
            delta_psi=delta_psi_automation_cost(c_mp_surcharge, c_bar_a=c_a),
            description="+10% surcharge on amortised machine purchase ($5.99/h -> +$0.599/h)",
        ),
        PolicyLever(
            name="Full BD premium elimination (-$2.31/h)",
            category="Structural",
            delta_psi=delta_psi_automation_cost(-r.premium.total, c_bar_a=c_a),
            description="Developed-country parity (eliminate all 6 BD premium components)",
        ),
    ]


def simulate_policy_levers(
    tasks_df: pd.DataFrame | None = None,
    base_stratum: StratumName = "medium",
    base_year: int = 2026,
    params: CostParams | None = None,
    ref: ReferenceCosts | None = None,
    levers: list[PolicyLever] | None = None,
) -> pd.DataFrame:
    """Simulate Table 9 policy counterfactuals relative to the base regime."""
    p = params or CostParams()
    df = load_tasks() if tasks_df is None else tasks_df
    psi_base = stratum_offset(stratum=base_stratum, year=base_year, params=p, ref=ref)
    base_exp = compute_exposure(df, psi=psi_base, params=p)

    lever_list = default_policy_levers(ref=ref) if levers is None else levers
    rows = [
        {
            "lever": "Baseline",
            "category": "Reference",
            "delta_psi": 0.0,
            "new_psi": round(psi_base, 4),
            "tasks_exposed": base_exp["n_tasks_exposed"],
            "delta_tasks": 0,
            "workers_exposed_m": round(base_exp["workers_exposed_m"], 3),
            "delta_workers_m": 0.0,
            "women_exposed_m": round(base_exp["women_exposed_m"], 3),
            "delta_women_m": 0.0,
            "description": f"{base_stratum} stratum, {base_year}",
        }
    ]
    for lv in lever_list:
        new_psi = psi_base + lv.delta_psi
        exp = compute_exposure(df, psi=new_psi, params=p)
        rows.append(
            {
                "lever": lv.name,
                "category": lv.category,
                "delta_psi": round(lv.delta_psi, 4),
                "new_psi": round(new_psi, 4),
                "tasks_exposed": exp["n_tasks_exposed"],
                "delta_tasks": exp["n_tasks_exposed"] - base_exp["n_tasks_exposed"],
                "workers_exposed_m": round(exp["workers_exposed_m"], 3),
                "delta_workers_m": round(
                    exp["workers_exposed_m"] - base_exp["workers_exposed_m"], 3
                ),
                "women_exposed_m": round(exp["women_exposed_m"], 3),
                "delta_women_m": round(exp["women_exposed_m"] - base_exp["women_exposed_m"], 3),
                "description": lv.description,
            }
        )
    return pd.DataFrame(rows)
