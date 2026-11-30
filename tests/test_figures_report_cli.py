"""Tests for figure rendering, full reproduction report, and CLI subcommands."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from scs.cli import main as cli_main
from scs.figures import generate_all_figures
from scs.report import df_to_markdown, reproduce_all


def test_generate_all_figures(tmp_path: Path) -> None:
    paths = generate_all_figures(tmp_path)
    assert len(paths) == 5
    for p in paths.values():
        assert p.exists()
        assert p.stat().st_size > 1_000


def test_reproduce_all_and_cli(tmp_path: Path, capsys) -> None:
    out_dir = tmp_path / "out"
    assert cli_main(["reproduce", "--out", str(out_dir)]) == 0
    assert (out_dir / "summary.md").exists()
    assert len(list((out_dir / "tables").glob("*.csv"))) == 9
    assert len(list((out_dir / "tables").glob("*.md"))) == 9
    assert len(list((out_dir / "figures").glob("*.png"))) == 5

    res = reproduce_all(tmp_path / "direct")
    assert res["summary_path"].exists()

    assert cli_main(["frontier", "--year", "2026", "--stratum", "medium"]) == 0
    assert cli_main(["frontier", "--year", "2026", "--stratum", "medium", "--dc"]) == 0
    assert cli_main(["task", "--x", "8", "--y", "4", "--z", "3"]) == 0
    assert cli_main(["policy"]) == 0
    assert cli_main(["dp", "--year", "2026", "--stratum", "medium", "--chain", "stages"]) == 0
    assert cli_main(["dp", "--year", "2026", "--stratum", "medium", "--chain", "tasks"]) == 0
    captured = capsys.readouterr()
    assert "Frontier [BD, medium, 2026]" in captured.out
    assert "Bellman DP" in captured.out


def test_df_to_markdown_preserves_fractional_years() -> None:
    df = pd.DataFrame({"t_star": [2025.95, 2026.0, -0.0969, 0.0]})
    md = df_to_markdown(df)
    assert "| 2025.95 |" in md
    assert "| 2026 |" in md
    assert "| -0.0969 |" in md
    assert "| 0 |" in md
