# Changelog

All notable changes to `scs-model` are documented in this file.

## [Unreleased]

### Fixed
- `tasks.csv`, `calibration.json`, the README, figures and reports named published sources for task-level adoption, workforce, female-share and rank values that are the authors' estimates. They are now labelled as estimates. No numerical value changed.

## [0.1.0] - 2026-11-30

### Added
- Initial open-source replication package implementing the Static Cost Substitution (SCS) framework.
- Exact task inventory (12 RMG tasks), calibration metadata, and deterministic 36-cell dataset reconstruction (`scs.data.reconstruct`).
- Core modules: `params`, `tasks`, `costs`, `decision`, `frontier`, `coupling`, `estimation`, `validation`, `gender`, `policy`, `figures`, `report`, and `cli`.
- Interactive Streamlit explorer (`scs.app.streamlit_app`) and quickstart script (`examples/quickstart.py`).
- Automated test suite (`tests/`) and GitHub Actions CI workflow (`.github/workflows/ci.yml`).
