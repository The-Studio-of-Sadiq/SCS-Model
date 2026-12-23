"""Loaders for bundled RMG task inventory, calibration metadata, and 36-cell data."""

from __future__ import annotations

import json
from dataclasses import dataclass
from importlib import resources
from typing import Any

import pandas as pd


@dataclass(frozen=True)
class Task:
    """Single RMG production task in the 3D task space Omega = [0, 10]^3.

    ``observed_adoption``, ``female_share``, ``workforce_share`` and ``historical_rank``
    are the authors' estimates, not observed data. The names are kept for compatibility.
    """

    task_id: int
    name: str
    stage: str
    x: float
    y: float
    z: float
    wage_grade: str
    monthly_wage_bdt_2026: float
    observed_adoption: float
    female_share: float
    workforce_share: float
    historical_rank: int
    source_citation: str

    def __post_init__(self) -> None:
        for axis, val in (("x", self.x), ("y", self.y), ("z", self.z)):
            if not (0.0 <= val <= 10.0):
                raise ValueError(f"Task {self.name!r} coordinate {axis}={val} outside [0, 10].")


def _data_file(filename: str) -> resources.abc.Traversable:
    return resources.files("scs.data").joinpath(filename)


def load_tasks() -> pd.DataFrame:
    """Load the 12-task Bangladesh RMG benchmark inventory as a DataFrame.

    Adoption, female share, workforce share and rank are the authors' estimates with no
    published source; see the ``source_citation`` column.
    """
    with _data_file("tasks.csv").open("r", encoding="utf-8") as fh:
        return pd.read_csv(fh)


def load_task_objects() -> list[Task]:
    """Load the 12-task inventory as validated :class:`Task` dataclass instances."""
    df = load_tasks()
    tasks: list[Task] = []
    for row in df.to_dict(orient="records"):
        tasks.append(
            Task(
                task_id=int(row["task_id"]),
                name=str(row["name"]),
                stage=str(row["stage"]),
                x=float(row["x"]),
                y=float(row["y"]),
                z=float(row["z"]),
                wage_grade=str(row["wage_grade"]),
                monthly_wage_bdt_2026=float(row["monthly_wage_bdt_2026"]),
                observed_adoption=float(row["observed_adoption"]),
                female_share=float(row["female_share"]),
                workforce_share=float(row["workforce_share"]),
                historical_rank=int(row["historical_rank"]),
                source_citation=str(row["source_citation"]),
            )
        )
    return tasks


def load_calibration() -> dict[str, Any]:
    """Load calibration metadata, factor prices, and source URLs from JSON."""
    with _data_file("calibration.json").open("r", encoding="utf-8") as fh:
        return dict(json.load(fh))


def load_cells_36() -> pd.DataFrame:
    """Load the deterministic 36-cell (12 tasks x 3 strata) dataset."""
    with _data_file("cells_36_reconstructed.csv").open("r", encoding="utf-8") as fh:
        return pd.read_csv(fh)
