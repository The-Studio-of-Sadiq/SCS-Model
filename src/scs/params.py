"""Core parameter dataclasses and published calibration constants for the SCS model."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Literal

StratumName = Literal["small", "medium", "large"]

WORKFORCE_TOTAL_M: float = 4.20
WORKFORCE_FEMALE_M: float = 2.253
T_BAR_HOURS: float = 18_200.0
BDT_PER_USD: float = 122.81
HOURS_PER_MONTH: float = 208.0
MANUAL_STATION_WORKERS: float = 10.5
SUPERVISION_MULTIPLIER: float = 1.40

WAGE_SERIES_BDT: dict[int, float] = {
    2013: 5_300.0,
    2018: 8_000.0,
    2023: 12_500.0,
    2026: 17_000.0,
}

GRADE_WAGES_2026_BDT: dict[str, float] = {
    "Grade4": 17_000.0,
    "Grade3": 19_200.0,
    "Grade2": 20_000.0,
    "Grade1": 21_500.0,
}

COUPLING_KAPPA: dict[str, float] = {
    "Cutting->Sewing": -0.08,
    "Sewing->QC": 0.10,
    "Sewing/QC->Finishing": 0.12,
    "Finishing->Packing": 0.15,
}

PUBLISHED_TABLE5: dict[str, dict[str, float]] = {
    "ln_c_a": {
        "const": 1.7170,
        "phi": -0.0767,
        "delta1": 0.2073,
        "delta2": 0.1788,
        "medium": -0.1566,
        "large": -0.3140,
        "r2": 0.9978,
    },
    "ln_c_l": {
        "const": 1.3860,
        "eta0": 0.0628,
        "eta1": 0.0305,
        "eta2": 0.0612,
        "medium": 0.0776,
        "large": 0.1256,
        "r2": 0.9713,
    },
}

PUBLISHED_TABLE6: dict[str, dict[str, float]] = {
    "base": {
        "beta0": -0.5588,
        "beta1": 0.1348,
        "beta2": -0.4545,
        "beta3": 0.2580,
        "auc": 0.9406,
        "accuracy": 0.833,
    },
    "stratum": {
        "beta0": -0.9944,
        "beta1": 0.1419,
        "beta2": -0.4854,
        "beta3": 0.2742,
        "medium": 0.4036,
        "large": 0.8523,
        "auc": 0.9906,
        "accuracy": 0.944,
    },
}


@dataclass(frozen=True)
class Stratum:
    """Firm-size stratum definition for Bangladesh RMG factories."""

    name: StratumName
    worker_band: str
    automation_cost_multiplier: float
    female_share: float
    wage_multiplier: float = 1.00


STRATA: dict[StratumName, Stratum] = {
    "small": Stratum(
        name="small",
        worker_band="<500 workers",
        automation_cost_multiplier=1.18,
        female_share=0.6123,
        wage_multiplier=1.00,
    ),
    "medium": Stratum(
        name="medium",
        worker_band="500-1000 workers",
        automation_cost_multiplier=1.00,
        female_share=0.5607,
        wage_multiplier=1.00,
    ),
    "large": Stratum(
        name="large",
        worker_band=">1000 workers",
        automation_cost_multiplier=0.86,
        female_share=0.5205,
        wage_multiplier=1.06,
    ),
}


@dataclass(frozen=True)
class PremiumComponents:
    """Bangladesh-specific automation cost premium over developed-country baseline (USD/h).

    Components sum to USD 2.31/h (+30.8% over USD 7.50/h DC baseline, 23.5% of USD 9.81/h BD cost).
    """

    c_MP_duty: float = 0.78
    c_MI_infra: float = 0.42
    c_HT_lit: float = 0.35
    c_T_bd: float = 0.30
    c_EC_gen: float = 0.24
    c_RM_duty: float = 0.22

    @property
    def total(self) -> float:
        """Total Bangladesh automation premium in USD/h."""
        return (
            self.c_MP_duty
            + self.c_MI_infra
            + self.c_HT_lit
            + self.c_T_bd
            + self.c_EC_gen
            + self.c_RM_duty
        )

    def pct_of_dc(self, c_a_dc: float = 7.50) -> float:
        """Percentage premium over developed-country benchmark automation cost."""
        return 100.0 * self.total / c_a_dc

    def pct_of_bd(self, c_a_bd: float = 9.81) -> float:
        """Share of Bangladesh medium-stratum automation cost attributable to premium."""
        return 100.0 * self.total / c_a_bd

    def as_dict(self) -> dict[str, float]:
        """Return premium components as an ordered dictionary."""
        return {
            "c_MP_duty": self.c_MP_duty,
            "c_MI_infra": self.c_MI_infra,
            "c_HT_lit": self.c_HT_lit,
            "c_T_bd": self.c_T_bd,
            "c_EC_gen": self.c_EC_gen,
            "c_RM_duty": self.c_RM_duty,
        }


@dataclass(frozen=True)
class ReferenceCosts:
    """Hourly reference costs c_bar_A and c_bar_L and their underlying components.

    Automation reference cost:
        c_bar_A = (c_MP + c_MI + c_T) / T_bar + c_RM + c_HT + c_EC + c_MW
    Labour reference cost:
        c_bar_L = c_HS + c_HL + c_HF
    Default values reproduce the medium-stratum 2026 benchmark c_bar_A = 9.81 USD/h
    (with c_MP / T_bar = 5.99 USD/h) and DC counterfactual c_bar_A^DC = 7.50 USD/h.
    """

    # Capital & transition outlays (USD, amortised over T_bar = 18,200 hours)
    c_MP: float = 109_018.0  # 5.99 * 18,200
    c_MI: float = 13_104.0   # 0.72 * 18,200
    c_T: float = 8_190.0     # 0.45 * 18,200
    T_bar: float = T_BAR_HOURS

    # Ongoing hourly automation costs (USD/h)
    c_RM: float = 0.72
    c_HT: float = 0.85
    c_EC: float = 0.64
    c_MW: float = 0.44

    # Hourly labour reference components (USD/h) for a manual station
    c_HL: float = 6.9878
    c_HS: float = 1.92
    c_HF: float = 0.8751

    # Bangladesh premium decomposition relative to DC baseline
    premium: PremiumComponents = field(default_factory=PremiumComponents)

    @property
    def c_mp_hourly(self) -> float:
        """Amortised machine-purchase cost per operating hour (c_MP / T_bar)."""
        return self.c_MP / self.T_bar

    @property
    def c_mi_hourly(self) -> float:
        """Amortised installation & infrastructure cost per operating hour (c_MI / T_bar)."""
        return self.c_MI / self.T_bar

    @property
    def c_t_hourly(self) -> float:
        """Amortised transition friction cost per operating hour (c_T / T_bar)."""
        return self.c_T / self.T_bar

    @property
    def c_bar_A(self) -> float:
        """Automation reference cost c_bar_A (USD/h)."""
        return (
            (self.c_MP + self.c_MI + self.c_T) / self.T_bar
            + self.c_RM
            + self.c_HT
            + self.c_EC
            + self.c_MW
        )

    @property
    def c_bar_L(self) -> float:
        """Labour reference cost c_bar_L = c_HS + c_HL + c_HF (USD/h)."""
        return self.c_HS + self.c_HL + self.c_HF

    @classmethod
    def developed_country(cls) -> ReferenceCosts:
        """Return developed-country counterfactual (c_bar_A^DC = 7.50 USD/h)."""
        prem = PremiumComponents()
        base = cls()
        return cls(
            c_MP=(base.c_mp_hourly - prem.c_MP_duty) * base.T_bar,
            c_MI=(base.c_mi_hourly - prem.c_MI_infra) * base.T_bar,
            c_T=(base.c_t_hourly - prem.c_T_bd) * base.T_bar,
            T_bar=base.T_bar,
            c_RM=base.c_RM - prem.c_RM_duty,
            c_HT=base.c_HT - prem.c_HT_lit,
            c_EC=base.c_EC - prem.c_EC_gen,
            c_MW=base.c_MW,
            c_HL=base.c_HL,
            c_HS=base.c_HS,
            c_HF=base.c_HF,
            premium=PremiumComponents(0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
        )

    @classmethod
    def from_factor_prices(
        cls,
        monthly_wage_bdt: float = 17_000.0,
        bdt_per_usd: float = BDT_PER_USD,
        hours_per_month: float = HOURS_PER_MONTH,
        station_workers: float = MANUAL_STATION_WORKERS,
        supervision_mult: float = SUPERVISION_MULTIPLIER,
        premium: PremiumComponents | None = None,
    ) -> ReferenceCosts:
        """Construct ReferenceCosts from Bangladesh factor prices.

        Maps monthly entry wage, exchange rate, station headcount, and the 1.40x
        supervision/facilitation multiplier into c_HL, c_HS, and c_HF, and adjusts
        c_bar_A by any change in the Bangladesh premium relative to default (2.31 USD/h).
        """
        hourly_worker_usd = monthly_wage_bdt / hours_per_month / bdt_per_usd
        c_hl = hourly_worker_usd * station_workers
        total_labour = c_hl * supervision_mult
        # Split the 40% overhead into supervision (c_HS) and facilitation/fringe (c_HF)
        overhead = total_labour - c_hl
        c_hs = 0.687 * overhead
        c_hf = 0.313 * overhead

        dc = cls.developed_country()
        prem = premium if premium is not None else PremiumComponents()
        return cls(
            c_MP=(dc.c_mp_hourly + prem.c_MP_duty) * dc.T_bar,
            c_MI=(dc.c_mi_hourly + prem.c_MI_infra) * dc.T_bar,
            c_T=(dc.c_t_hourly + prem.c_T_bd) * dc.T_bar,
            T_bar=dc.T_bar,
            c_RM=dc.c_RM + prem.c_RM_duty,
            c_HT=dc.c_HT + prem.c_HT_lit,
            c_EC=dc.c_EC + prem.c_EC_gen,
            c_MW=dc.c_MW,
            c_HL=c_hl,
            c_HS=c_hs,
            c_HF=c_hf,
            premium=prem,
        )


@dataclass(frozen=True)
class CostParams:
    """Published structural parameters from Table 5 and Eq. 1–2, 11–12.

    Eq 1: c_A(tau, t) = c_bar_A(t) * exp(phi * x + delta1 * y + delta2 * z)
    Eq 2: c_L(tau, t) = c_bar_L(t) * exp(eta0 * x + eta1 * y + eta2 * z)
    """

    const_a: float = 1.7170
    phi: float = -0.0767
    delta1: float = 0.2073
    delta2: float = 0.1788
    a_medium: float = -0.1566
    a_large: float = -0.3140

    const_l: float = 1.3860
    eta0: float = 0.0628
    eta1: float = 0.0305
    eta2: float = 0.0612
    l_medium: float = 0.0776
    l_large: float = 0.1256

    sigma: float = 1.0
    base_year: int = 2026
    drift_per_year: float = 0.074
    real_wage_growth: float = 0.045
    hardware_decline: float = 0.030

    @property
    def normal_vector(self) -> tuple[float, float, float]:
        """Frontier hyperplane normal n = (phi - eta0, delta1 - eta1, delta2 - eta2) (Eq. 11)."""
        return (
            self.phi - self.eta0,
            self.delta1 - self.eta1,
            self.delta2 - self.eta2,
        )

    @property
    def satisfies_rbtc(self) -> bool:
        """Check Eq. 3 RBTC condition: delta1 > eta1 and delta2 > eta2."""
        return (self.delta1 > self.eta1) and (self.delta2 > self.eta2)

    def ln_c_bar_a(self, stratum: StratumName = "medium") -> float:
        """Base-year (2026) log automation reference cost intercept for stratum."""
        if stratum == "small":
            return self.const_a
        if stratum == "medium":
            return self.const_a + self.a_medium
        if stratum == "large":
            return self.const_a + self.a_large
        raise ValueError(f"Unknown stratum: {stratum!r}")

    def ln_c_bar_l(self, stratum: StratumName = "medium") -> float:
        """Base-year (2026) log labour reference cost intercept for stratum."""
        if stratum == "small":
            return self.const_l
        if stratum == "medium":
            return self.const_l + self.l_medium
        if stratum == "large":
            return self.const_l + self.l_large
        raise ValueError(f"Unknown stratum: {stratum!r}")

    def c_bar_a(self, stratum: StratumName = "medium") -> float:
        """Base-year (2026) structural automation reference cost exp(ln c_bar_A)."""
        return math.exp(self.ln_c_bar_a(stratum))

    def c_bar_l(self, stratum: StratumName = "medium") -> float:
        """Base-year (2026) structural labour reference cost exp(ln c_bar_L)."""
        return math.exp(self.ln_c_bar_l(stratum))

    def psi_base(self, stratum: StratumName = "medium") -> float:
        """Base-year (2026) frontier offset psi = ln(c_bar_L / c_bar_A) (Eq. 12)."""
        return self.ln_c_bar_l(stratum) - self.ln_c_bar_a(stratum)

    def probit_betas(
        self, stratum: StratumName = "medium", sigma: float | None = None
    ) -> tuple[float, float, float, float]:
        """Structural probit coefficients (beta0, beta1, beta2, beta3):

        beta0 = ln(c_bar_L / c_bar_A) / sigma
        beta1 = (eta0 - phi) / sigma
        beta2 = (eta1 - delta1) / sigma
        beta3 = (eta2 - delta2) / sigma
        """
        s = self.sigma if sigma is None else sigma
        if s <= 0.0:
            raise ValueError("sigma must be strictly positive for finite probit betas.")
        return (
            self.psi_base(stratum) / s,
            (self.eta0 - self.phi) / s,
            (self.eta1 - self.delta1) / s,
            (self.eta2 - self.delta2) / s,
        )
