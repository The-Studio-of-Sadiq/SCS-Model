"""Deterministic reconstruction of the 36-cell (12 tasks x 3 strata) dataset.

Note on provenance:
The first version of the paper gave task-level coordinates, task adoption, stratum
multipliers, Table 5 OLS parameters, and summary statistics of the 36-cell
adoption matrix (mean 40.1%, sd 26.8%, min 2%, max 92%), but not
the raw 36-cell table. This module reconstructs a deterministic 36-cell dataset
from those moments for code verification and educational replication.

The task adoption, workforce and female shares are the authors' own estimates, not
observed data, and have been withdrawn from the revised paper. Nothing fitted to
these cells is empirical evidence.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm

DEFAULT_SEED = 20261130

# Probit-scale stratum shifts calibrated so:
# - small < medium < large adoption holds strictly for all 12 tasks
# - 36-cell summary matches published moments (~40.1% mean, ~26.8% sd, [0.02, 0.92])
STRATUM_ADOPTION_SHIFTS: dict[str, float] = {
    "small": -0.42,
    "medium": -0.02,
    "large": 0.43,
}

STRATUM_ORDER: tuple[str, ...] = ("small", "medium", "large")


def reconstruct_cells_36(seed: int = DEFAULT_SEED) -> pd.DataFrame:
    """Reconstruct the 36-cell (12 tasks x 3 strata) dataset deterministically.

    Parameters
    ----------
    seed:
        Random seed for the tiny Gaussian log-cost residuals sized to match
        the published Table 5 R-squared values (0.9978 for automation cost,
        0.9713 for labour cost).
    """
    data_dir = Path(__file__).resolve().parent
    tasks_df = pd.read_csv(data_dir / "tasks.csv")
    rng = np.random.default_rng(seed)

    rows: list[dict[str, object]] = []
    for _, task in tasks_df.iterrows():
        x = float(task["x"])
        y = float(task["y"])
        z = float(task["z"])
        obs_adopt = float(task["observed_adoption"])
        z_adopt = float(norm.ppf(obs_adopt))

        for stratum in STRATUM_ORDER:
            is_medium = 1 if stratum == "medium" else 0
            is_large = 1 if stratum == "large" else 0

            ln_c_a_hat = (
                1.7170
                - 0.0767 * x
                + 0.2073 * y
                + 0.1788 * z
                - 0.1566 * is_medium
                - 0.3140 * is_large
            )
            ln_c_l_hat = (
                1.3860
                + 0.0628 * x
                + 0.0305 * y
                + 0.0612 * z
                + 0.0776 * is_medium
                + 0.1256 * is_large
            )

            adoption = float(
                np.clip(norm.cdf(z_adopt + STRATUM_ADOPTION_SHIFTS[stratum]), 0.02, 0.92)
            )
            rows.append(
                {
                    "task_id": int(task["task_id"]),
                    "name": str(task["name"]),
                    "stage": str(task["stage"]),
                    "stratum": stratum,
                    "is_medium": is_medium,
                    "is_large": is_large,
                    "x": x,
                    "y": y,
                    "z": z,
                    "ln_c_a_hat": ln_c_a_hat,
                    "ln_c_l_hat": ln_c_l_hat,
                    "adoption": round(adoption, 4),
                    "high_adoption": int(adoption >= 0.35),
                    "workforce_share": float(task["workforce_share"]),
                    "workforce_weight": round(float(task["workforce_share"]) * 100.0, 4),
                    "female_share": float(task["female_share"]),
                }
            )

    df = pd.DataFrame(rows)

    # Size Gaussian residuals to match Table 5 R^2 = 0.9978 (ln_c_a) and 0.9713 (ln_c_l)
    sigma_a = float(np.std(df["ln_c_a_hat"], ddof=1) * np.sqrt((1.0 - 0.9978) / 0.9978))
    sigma_l = float(np.std(df["ln_c_l_hat"], ddof=1) * np.sqrt((1.0 - 0.9713) / 0.9713))

    eps_a = rng.normal(0.0, sigma_a, size=len(df))
    eps_l = rng.normal(0.0, sigma_l, size=len(df))
    # Center residuals so means match the published structural intercepts closely
    eps_a -= np.mean(eps_a)
    eps_l -= np.mean(eps_l)

    df["ln_c_a"] = np.round(df["ln_c_a_hat"] + eps_a, 6)
    df["ln_c_l"] = np.round(df["ln_c_l_hat"] + eps_l, 6)
    df["c_a"] = np.round(np.exp(df["ln_c_a"]), 6)
    df["c_l"] = np.round(np.exp(df["ln_c_l"]), 6)

    cols = [
        "task_id",
        "name",
        "stage",
        "stratum",
        "is_medium",
        "is_large",
        "x",
        "y",
        "z",
        "ln_c_a",
        "ln_c_l",
        "c_a",
        "c_l",
        "adoption",
        "high_adoption",
        "workforce_share",
        "workforce_weight",
        "female_share",
    ]
    return df[cols]


def save_reconstructed_cells(path: Path | None = None, seed: int = DEFAULT_SEED) -> Path:
    """Write the reconstructed 36-cell CSV to disk and return its path."""
    target = path or (Path(__file__).resolve().parent / "cells_36_reconstructed.csv")
    df = reconstruct_cells_36(seed=seed)
    df.to_csv(target, index=False, encoding="utf-8")
    return target


if __name__ == "__main__":
    out_path = save_reconstructed_cells()
    print(f"Wrote reconstructed 36-cell dataset to {out_path}")
