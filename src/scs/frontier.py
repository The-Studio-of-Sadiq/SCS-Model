"""Automation frontier hyperplane (Eq. 11–12), classification, and threshold times (Prop. 2)."""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np
import pandas as pd
from scipy.optimize import brentq

from scs.params import WAGE_SERIES_BDT, CostParams, ReferenceCosts, StratumName
from scs.tasks import load_tasks


def frontier_normal(params: CostParams | None = None) -> np.ndarray:
    """Return frontier hyperplane normal vector n = (phi - eta0, delta1 - eta1, delta2 - eta2)."""
    p = params or CostParams()
    return np.array(p.normal_vector, dtype=float)


def automation_index(
    x: float | np.ndarray,
    y: float | np.ndarray,
    z: float | np.ndarray,
    params: CostParams | None = None,
) -> float | np.ndarray:
    """Compute task automation index R_i (Eq. 11):

        R_i = (phi - eta0)*x + (delta1 - eta1)*y + (delta2 - eta2)*z
    """
    n0, n1, n2 = (params or CostParams()).normal_vector
    res = n0 * np.asarray(x, dtype=float) + n1 * np.asarray(y, dtype=float) + n2 * np.asarray(
        z, dtype=float
    )
    return float(res) if np.ndim(res) == 0 else res


def frontier_offset(c_bar_l: float, c_bar_a: float) -> float:
    """Compute frontier offset psi(t) = ln(c_bar_L / c_bar_A) (Eq. 12)."""
    if c_bar_l <= 0.0 or c_bar_a <= 0.0:
        raise ValueError("Reference costs must be strictly positive.")
    return math.log(c_bar_l / c_bar_a)


def stratum_offset(
    stratum: StratumName = "medium",
    year: int = 2026,
    params: CostParams | None = None,
    developed_country: bool = False,
    ref: ReferenceCosts | None = None,
    mode: str = "auto",
) -> float:
    """Compute frontier offset psi(t) for a firm stratum, year, and DC counterfactual.

    When ``mode == "auto"``:
    - When both ``year`` and ``params.base_year`` are in ``WAGE_SERIES_BDT``,
      adjusts psi by ``ln(w_year / w_base_year)``.
    - Otherwise uses linear drift ``params.drift_per_year * (year - params.base_year)``.
    When ``mode == "linear"``, linear drift is always used.
    When ``ref`` is given, shifts psi by
    ``ln(ref.c_bar_L / default.c_bar_L) - ln(ref.c_bar_A / default.c_bar_A)``
    (with ``c_bar_A`` replaced by ``c_bar_A^DC`` when ``developed_country=True``).
    When ``developed_country=True``, adds ``ln(default.c_bar_A / c_bar_A^DC)``
    regardless of ``ref``.
    """
    p = params or CostParams()
    default_ref = ReferenceCosts()
    psi = p.psi_base(stratum)

    if mode == "auto" and year in WAGE_SERIES_BDT and p.base_year in WAGE_SERIES_BDT:
        psi += math.log(WAGE_SERIES_BDT[year] / WAGE_SERIES_BDT[p.base_year])
    elif mode in ("auto", "linear"):
        psi += p.drift_per_year * float(year - p.base_year)
    else:
        raise ValueError(f"Unknown offset mode: {mode!r}")

    if ref is not None:
        psi += math.log(ref.c_bar_L / default_ref.c_bar_L)
        if not developed_country:
            psi -= math.log(ref.c_bar_A / default_ref.c_bar_A)

    if developed_country:
        c_a_dc = ReferenceCosts.developed_country().c_bar_A
        psi += math.log(default_ref.c_bar_A / c_a_dc)

    return psi


def psi_projection(
    years: np.ndarray | list[float],
    stratum: StratumName = "medium",
    params: CostParams | None = None,
    developed_country: bool = False,
    ref: ReferenceCosts | None = None,
) -> np.ndarray:
    """Project psi(t) = psi_base + g * (t - 2026) across an array of years."""
    p = params or CostParams()
    psi_0 = stratum_offset(
        stratum=stratum,
        year=p.base_year,
        params=p,
        developed_country=developed_country,
        ref=ref,
        mode="linear",
    )
    t_arr = np.asarray(years, dtype=float)
    return psi_0 + p.drift_per_year * (t_arr - float(p.base_year))


def classify_tasks(
    tasks_df: pd.DataFrame,
    psi: float,
    params: CostParams | None = None,
) -> pd.DataFrame:
    """Classify tasks relative to frontier offset psi: automatable iff R_i < psi."""
    p = params or CostParams()
    out = tasks_df.copy()
    r_vals = automation_index(
        out["x"].to_numpy(dtype=float),
        out["y"].to_numpy(dtype=float),
        out["z"].to_numpy(dtype=float),
        params=p,
    )
    out["R_i"] = r_vals
    out["psi"] = float(psi)
    out["margin_psi_minus_R"] = float(psi) - out["R_i"]
    out["automatable"] = out["R_i"] < float(psi)
    return out


def threshold_time_closed_form(
    r_i: float | np.ndarray,
    psi_0: float,
    drift: float,
    t0: float = 2026.0,
) -> float | np.ndarray:
    """Proposition 2 closed-form threshold year under linear drift:

        t_i* = t0 + (R_i - psi_0) / g
    """
    if drift <= 0.0:
        raise ValueError("Drift rate g must be strictly positive.")
    res = t0 + (np.asarray(r_i, dtype=float) - psi_0) / drift
    return float(res) if np.ndim(res) == 0 else res


def threshold_time_brentq(
    r_i: float,
    psi_fn: Callable[[float], float],
    bracket: tuple[float, float] = (1990.0, 2100.0),
) -> float:
    """Proposition 2 generic root-finder solving R_i = psi(t_i*) via ``scipy.optimize.brentq``."""
    lo, hi = float(bracket[0]), float(bracket[1])

    def objective(t: float) -> float:
        return float(psi_fn(t) - r_i)

    # Expand bracket symmetrically up to 10 times if the root lies outside initial bounds
    for _ in range(10):
        f_lo = objective(lo)
        f_hi = objective(hi)
        if f_lo == 0.0:
            return lo
        if f_hi == 0.0:
            return hi
        if f_lo * f_hi < 0.0:
            return float(brentq(objective, lo, hi, xtol=1e-10))
        span = hi - lo
        lo -= span
        hi += span

    raise ValueError(f"Could not bracket root R_i={r_i:.4f} within expanded bounds [{lo}, {hi}].")


def compute_task_frontier_table(
    tasks_df: pd.DataFrame | None = None,
    params: CostParams | None = None,
    stratum: StratumName = "medium",
) -> pd.DataFrame:
    """Build Table 7: all 12 tasks ranked by R_i with regime status and threshold year t_i*."""
    p = params or CostParams()
    df = load_tasks() if tasks_df is None else tasks_df.copy()

    psi_2023 = stratum_offset(stratum=stratum, year=2023, params=p)
    psi_2026 = stratum_offset(stratum=stratum, year=2026, params=p)
    psi_dc = stratum_offset(stratum=stratum, year=2026, params=p, developed_country=True)
    psi_2031 = stratum_offset(stratum=stratum, year=2031, params=p)

    r_vals = automation_index(
        df["x"].to_numpy(dtype=float),
        df["y"].to_numpy(dtype=float),
        df["z"].to_numpy(dtype=float),
        params=p,
    )
    df["R_i"] = r_vals
    df["auto_2023"] = df["R_i"] < psi_2023
    df["auto_2026"] = df["R_i"] < psi_2026
    df["auto_dc_2026"] = df["R_i"] < psi_dc
    df["auto_2031"] = df["R_i"] < psi_2031
    df["threshold_year_t_star"] = threshold_time_closed_form(
        df["R_i"].to_numpy(dtype=float),
        psi_0=psi_2026,
        drift=p.drift_per_year,
        t0=float(p.base_year),
    )

    df = df.sort_values("R_i", ascending=True).reset_index(drop=True)
    df["frontier_rank"] = np.arange(1, len(df) + 1)
    return df
