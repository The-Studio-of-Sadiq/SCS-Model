"""Reproduce every table, figure and JSON output of the TTE paper.

Usage (from the repository root or from tte_paper/):
    python tte_paper/reproduce.py

Runs tte_sim.py, then tte_robustness.py, writing to tte_paper/out/. Then it
prints SHA-256 checksums of the CSV and JSON outputs, so a rerun can be
compared with the committed files (for example with `git diff --stat out/`).
"""
from __future__ import annotations

import hashlib
import platform
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"


def run(script: str) -> None:
    t0 = time.time()
    print(f"[reproduce] running {script} ...", flush=True)
    subprocess.run([sys.executable, str(HERE / script)], cwd=HERE, check=True)
    print(f"[reproduce] {script} finished in {time.time() - t0:.1f} s", flush=True)


def main() -> None:
    import matplotlib, numpy, pandas, scipy  # noqa: E401

    print(f"[reproduce] Python {platform.python_version()} | numpy {numpy.__version__} | "
          f"scipy {scipy.__version__} | pandas {pandas.__version__} | matplotlib {matplotlib.__version__}")
    run("tte_sim.py")
    run("tte_robustness.py")
    print("[reproduce] output checksums (CSV/JSON):")
    for f in sorted(OUT.glob("*")):
        if f.suffix in {".csv", ".json"}:
            print(f"  {hashlib.sha256(f.read_bytes()).hexdigest()[:16]}  {f.name}")


if __name__ == "__main__":
    main()
