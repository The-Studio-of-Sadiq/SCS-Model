# TTE model: replication files

This folder holds the code and manuscript of *The Task-Technology Equilibrium (TTE) Model* (working paper, version 4, December 2026). It adds dynamics to the revised SCS paper in `../scs_paper/`.

**Do not cite the empirical results of versions 2 and 3.** They were fitted to the SCS authors' own estimates of adoption, employment and female shares, which have been withdrawn. Version 4 keeps the theory and uses published adoption figures only. Those figures are too few to identify the model, and the paper says so.

## Contents

| File | Purpose |
|---|---|
| `TTE_Model_Paper_v4.docx`, `TTE_paper_v4.md` | Current manuscript and its source |
| `tte_published.py` | Every number, table and figure in Sections 5 and 6; writes `out_v4/` |
| `test_published.py` | Tests |
| `build_docx_v4.py` | Builds the Word file (uses the styling in `build_docx_v3.py`) |
| `tte_sim.py` | Solvers and plots used by `tte_published.py`; its own `main()` reproduces version 3 |
| `TTE_paper_v3.md`, `TTE_Model_Paper_v3.docx`, `tte_robustness.py`, `build_docx_v3.py`, `out/` | Version 3, kept for the record |
| `TTE_paper.md`, `TTE_Model_Paper_v2.docx`, `build_docx.py`, `MODEL_SPEC.md` | Version 2, kept for the record |

## Inputs

- `../scs_paper/published_data.py`: published adoption figures with their sources.
- `../src/scs/data/tasks.csv`: task names, stages and scores (x, y, z) only. The scores are assumptions. The other columns are not used.

## Reproduce

Requires Python 3.10+ with numpy, scipy, pandas and matplotlib. It runs in a few seconds.

```
python tte_published.py
python -m pytest test_published.py
```

To rebuild the Word file you also need `pypandoc_binary` and `python-docx`:

```
python build_docx_v4.py
```

## Citation

Cite the SCS paper and software together with the TTE paper:

- Prince, G. K. K., Tabassum, S., & Jahan, M. K. (2026). *Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry*. SSRN Working Paper No. 7765579. https://doi.org/10.2139/ssrn.7765579
