# TTE model: replication files

This folder holds the code, data and manuscript files for *The Task-Technology Equilibrium (TTE) Model* (working paper, v3, December 2026). It builds on the SCS replication package in this repository (`src/scs/`), which supplies the inputs.

## Contents

| File | Purpose |
|---|---|
| `MODEL_SPEC.md` | Model specification and simulation plan |
| `tte_sim.py` | Calibration, adoption projections, scenarios, step response, 2-D spillover PDE (Tables 4–5, 7–9; Figs 1, 4–9) |
| `tte_robustness.py` | Bootstrap, model comparison with leave-one-task-out, stage residuals, task-selection and workforce-weight sensitivity, free-energy vs LQ check (Tables 5–6, Section 5.3; Figs 2–3) |
| `out/` | Machine-readable outputs: `results.json`, `results_robustness.json`, `table_*.csv`, `fig_*.png` |
| `reproduce.py` | One command that regenerates all outputs |
| `requirements.txt` | Pinned package versions |
| `TTE_paper_v3.md` | Manuscript source (pandoc Markdown with LaTeX maths) |
| `build_docx_v3.py` | Builds `TTE_Model_Paper_v3.docx` from the source with pandoc |
| `TTE_paper.md`, `build_docx.py` | Version 2 (kept for the record) |

## Inputs

- `../src/scs/data/tasks.csv`: the 12 SCS tasks (coordinates, observed adoption, workforce and female shares).
- `../src/scs/data/calibration.json`: SCS cost parameters, frontier offsets and policy shifts.

## Reproduce

Requires Python 3.10+. The exact versions used for the paper are pinned in `requirements.txt` (Python 3.14.7, numpy 2.4.6, scipy 1.18.1, pandas 2.3.3, matplotlib 3.11.2).

```
pip install -r tte_paper/requirements.txt
python tte_paper/reproduce.py
```

`reproduce.py` runs `tte_sim.py` and then `tte_robustness.py`, writes everything to `out/`, and prints checksums of the CSV and JSON outputs. Seeds are fixed (bootstrap 202606, weights 202607). The whole run takes a few minutes, most of it in the spillover PDE.

A rerun reproduces the committed outputs to numerical tolerance: values differ at around 1e-9 because of optimiser and floating-point noise. No number reported in the paper changes. The run-time fields in the JSON files will differ.

To rebuild the Word manuscript you also need `pypandoc_binary` and `python-docx`:

```
python tte_paper/build_docx_v3.py
```

## Data provenance and reuse

- All inputs are the published SCS calibration values in `../src/scs/data/` (MIT licence, as for this repository).
- Task coordinates were scored by the SCS authors from secondary sources.
- Adoption rates and workforce shares are compiled from public reports: iFactory (2026); BLF, BRAC University & Solidaridad (2025); BRAC University, ETI Bangladesh & GIZ (2023). These reports are cited, not redistributed.
- No firm-level microdata are used.
- SCS's synthetic 36-cell panel (`cells_36_reconstructed.csv`) is not used by TTE.

## Citation

Cite the SCS paper and software together with the TTE paper:

- Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry*. SSRN Working Paper No. 7765579. https://doi.org/10.2139/ssrn.7765579
