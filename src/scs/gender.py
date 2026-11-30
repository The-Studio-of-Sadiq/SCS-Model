"""Workforce and gendered automation exposure calculations across regimes and strata."""

from __future__ import annotations

from typing import Any

import pandas as pd

from scs.frontier import classify_tasks, stratum_offset
from scs.params import (
    WORKFORCE_FEMALE_M,
    WORKFORCE_TOTAL_M,
    CostParams,
    StratumName,
)
from scs.tasks import load_tasks


def compute_exposure(
    tasks_df: pd.DataFrame,
    psi: float,
    params: CostParams | None = None,
    total_workforce_m: float = WORKFORCE_TOTAL_M,
    total_female_m: float = WORKFORCE_FEMALE_M,
) -> dict[str, Any]:
    """Compute exposed task count, exposed workers (M), and exposed women (M) for offset psi.

    Formulas:
      workers_exposed_m = sum_{R_i < psi} workforce_share_i * total_workforce_m
      women_exposed_m   = sum_{R_i < psi} workforce_share_i * female_share_i * total_workforce_m
    """
    classified = classify_tasks(tasks_df, psi=psi, params=params)
    below = classified[classified["automatable"]]

    workers_share = float(below["workforce_share"].sum())
    workers_m = workers_share * total_workforce_m
    women_m = float((below["workforce_share"] * below["female_share"]).sum()) * total_workforce_m
    women_pct_of_female = 100.0 * women_m / total_female_m
    women_share_among_exposed = 100.0 * women_m / workers_m if workers_m > 0.0 else 0.0

    return {
        "psi": float(psi),
        "n_tasks_exposed": int(len(below)),
        "n_tasks_total": int(len(classified)),
        "workers_exposed_m": round(workers_m, 4),
        "workers_exposed_pct": round(100.0 * workers_share, 2),
        "women_exposed_m": round(women_m, 4),
        "women_exposed_pct_of_female": round(women_pct_of_female, 2),
        "female_share_within_exposed_pct": round(women_share_among_exposed, 2),
    }


def exposure_by_regime(
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
) -> pd.DataFrame:
    """Reproduce Table 8 exposure across benchmark historical, current, DC, and 2031 regimes."""
    p = params or CostParams()
    df = load_tasks() if tasks_df is None else tasks_df

    regimes: list[tuple[str, StratumName, int, bool]] = [
        ("BD 2023 (Medium)", "medium", 2023, False),
        ("BD 2026 (Small)", "small", 2026, False),
        ("BD 2026 (Medium)", "medium", 2026, False),
        ("BD 2026 (Large)", "large", 2026, False),
        ("DC Counterfactual 2026", "medium", 2026, True),
        ("BD 2031 Projection (Medium)", "medium", 2031, False),
    ]

    rows = []
    for label, stratum, year, dc in regimes:
        psi = stratum_offset(stratum=stratum, year=year, params=p, developed_country=dc)
        exp = compute_exposure(df, psi=psi, params=p)
        rows.append(
            {
                "regime": label,
                "stratum": stratum,
                "year": year,
                "developed_country": dc,
                "psi": round(psi, 4),
                "tasks_exposed": exp["n_tasks_exposed"],
                "tasks_total": exp["n_tasks_total"],
                "workers_exposed_m": round(exp["workers_exposed_m"], 3),
                "workers_exposed_pct": round(exp["workers_exposed_pct"], 1),
                "women_exposed_m": round(exp["women_exposed_m"], 3),
                "women_exposed_pct": round(exp["women_exposed_pct_of_female"], 1),
                "female_share_within_exposed_pct": round(
                    exp["female_share_within_exposed_pct"], 1
                ),
            }
        )
    return pd.DataFrame(rows)


def exposure_by_stratum(
    tasks_df: pd.DataFrame | None = None,
    year: int = 2026,
    params: CostParams | None = None,
) -> pd.DataFrame:
    """Compute exposure across small, medium, and large firm strata for a given year."""
    p = params or CostParams()
    df = load_tasks() if tasks_df is None else tasks_df
    rows = []
    for stratum in ("small", "medium", "large"):
        psi = stratum_offset(stratum=stratum, year=year, params=p)
        exp = compute_exposure(df, psi=psi, params=p)
        rows.append(
            {
                "stratum": stratum,
                "year": year,
                "psi": round(psi, 4),
                "tasks_exposed": exp["n_tasks_exposed"],
                "workers_exposed_m": round(exp["workers_exposed_m"], 3),
                "workers_exposed_pct": round(exp["workers_exposed_pct"], 1),
                "women_exposed_m": round(exp["women_exposed_m"], 3),
                "women_exposed_pct": round(exp["women_exposed_pct_of_female"], 1),
            }
        )
    return pd.DataFrame(rows)
