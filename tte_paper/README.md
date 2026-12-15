# TTE model: replication files

This folder holds the code, data and manuscript files for *The Task-Technology Equilibrium (TTE) Model* (working paper, v3, December 2026). It builds on the SCS replication package in this repository (`src/scs/`), which supplies the inputs.

## Contents

| File | Purpose |
|---|---|
| `MODEL_SPEC.md` | Model specification and simulation plan |
| `tte_sim.py` | Calibration, adoption projections, scenarios, step response, 2-D spillover PDE (Tables 4–5, 7–9; Figs 1, 4–9) |
| `tte_robustness.py` | Bootstrap, model comparison with leave-one-task-out, stage residuals, task-selection and workforce-weight sensitivity, free-energy vs LQ check (Tables 5–6, Section 5.3; Figs 2–3) |
| `out/` | Machine-readable outputs: `results.json`, `results_robustness.json`, `table_*.csv`, `fig_*.png` |
| `TTE_paper_v3.md` | Manuscript source (pandoc Markdown with LaTeX maths) |
| `build_docx_v3.py` | Builds `TTE_Model_Paper_v3.docx` from the source with pandoc |
| `TTE_paper.md`, `build_docx.py` | Version 2 (kept for the record) |

## Inputs

- `../src/scs/data/tasks.csv`: the 12 SCS tasks (coordinates, observed adoption, workforce and female shares).
- `../src/scs/data/calibration.json`: SCS cost parameters, frontier offsets and policy shifts.

## Reproduce

Requires Python 3.10+ with numpy, scipy, pandas and matplotlib.

```
pip install numpy scipy pandas matplotlib
python tte_sim.py
python tte_robustness.py
```

Seeds are fixed (bootstrap 202606, weights 202607). `tte_sim.py` runs in a few minutes, mostly in the PDE simulation. `tte_robustness.py` runs in under a minute.

To rebuild the Word file you also need `pypandoc_binary` and `python-docx`:

```
python build_docx_v3.py
```

## Citation

Cite the SCS paper and software together with the TTE paper:

- Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry*. SSRN Working Paper No. 7765579. https://doi.org/10.2139/ssrn.7765579
