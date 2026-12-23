# `scs-model`: Static Cost Substitution Replication Package

Open-source Python replication package for the research paper:
**"Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry"**  
*(Golam Kuadir Khan Prince, Sadia Tabassum, Mirza Khursed Jahan, 2026)*

> **Data status.** This package reproduces the first version of the paper. Its task-level adoption rates, workforce shares, female shares and adoption ranks are the authors' own estimates, not published or observed data, and they have been withdrawn. Do not cite the results that use them: exposure totals for workers and women, the Spearman and probit results, and the 36-cell data. The revised paper, in [`scs_paper/`](scs_paper/), uses published figures only.

## Overview

`scs-model` implements the **Static Cost Substitution (SCS)** task-level framework in a 3D task space $\Omega = [0, 10]^3$, where each production task $\tau_i = (x_i, y_i, z_i)$ is characterized by task intensity ($x$), task complexity ($y$), and skill requirement ($z$).

### Core Equations

- **Reference costs**:
  $$\bar{c}_A = \frac{c_{MP} + c_{MI} + c_T}{\bar{T}} + c_{RM} + c_{HT} + c_{EC} + c_{MW}, \qquad \bar{c}_L = c_{HS} + c_{HL} + c_{HF}$$
  with $\bar{T} = 18{,}200$ operating hours (7 years).
- **Task-level cost schedules (Eqs. 1–2)**:
  $$c_A(\tau, t) = \bar{c}_A(t)\exp(\phi x + \delta_1 y + \delta_2 z), \qquad c_L(\tau, t) = \bar{c}_L(t)\exp(\eta_0 x + \eta_1 y + \eta_2 z)$$
- **Routine-Biased Technological Change (RBTC, Eq. 3)**: $\delta_1 > \eta_1$ and $\delta_2 > \eta_2$.
- **Probit adoption & zero-noise limit**:
  $$P(D=1) = \Phi\!\left(\frac{\ln c_L - \ln c_A}{\sigma}\right) = \Phi(\beta_0 + \beta_1 x + \beta_2 y + \beta_3 z), \qquad \lim_{\sigma \to 0} D = \mathbf{1}[c_A < c_L]$$
- **Total realised & expected cost (Eqs. 7–8)**:
  $$C_T = \sum_i \left[D_i c_{A,i} + (1 - D_i) c_{L,i}\right], \qquad \mathbb{E}[C_T] = \sum_i \left[P_i c_{A,i} + (1 - P_i) c_{L,i}\right]$$
- **Automation frontier hyperplane (Eqs. 11–12)**:
  $$R_i = (\phi - \eta_0)x_i + (\delta_1 - \eta_1)y_i + (\delta_2 - \eta_2)z_i < \psi(t) = \ln\!\left(\frac{\bar{c}_L(t)}{\bar{c}_A(t)}\right)$$
  with normal vector $n = (\phi - \eta_0,\, \delta_1 - \eta_1,\, \delta_2 - \eta_2) = (-0.1395, +0.1768, +0.1176)$.
- **Threshold adoption year (Proposition 2)**:
  $$R_i = \psi(t_i^*) \implies t_i^* = t_0 + \frac{R_i - \psi_0}{g}$$
- **Sequential task coupling & Bellman DP (Eqs. 15–16)**:
  $$c_L(\tau_{i+1}\mid D_i) = c_L(\tau_{i+1})(1 + \kappa_i D_i), \qquad V_i(D_{i-1}) = \min_{D_i \in \{0,1\}} \left\{D_i c_{A,i} + (1-D_i)c_{L,i}(1+\kappa_{i-1}D_{i-1}) + V_{i+1}(D_i)\right\}$$

## Installation

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

For the optional Streamlit interactive explorer:

```bash
pip install -e ".[app]"
streamlit run src/scs/app/streamlit_app.py
```

## Quickstart

```python
from scs import CostParams, compute_task_frontier_table, exposure_by_regime, spearman_validation

params = CostParams()
print(spearman_validation(params=params))
print(compute_task_frontier_table(params=params)[["frontier_rank", "name", "R_i", "auto_2026"]])
print(exposure_by_regime(params=params))
```

Or run the bundled walkthrough script:

```bash
python examples/quickstart.py
```

## CLI Usage

```bash
# Reproduce all paper tables (CSV + Markdown) and figures (PNG)
scs reproduce --out results/

# Inspect the frontier for a firm stratum and year (add --dc for developed-country counterfactual)
scs frontier --year 2026 --stratum medium

# Evaluate a custom task coordinate (x, y, z)
scs task --x 8 --y 4 --z 3 --year 2026 --stratum medium

# Simulate Table 9 policy counterfactual levers
scs policy --year 2026 --stratum medium

# Solve the sequential coupling Bellman DP
scs dp --year 2026 --stratum medium --chain stages
```

## Reproducing All Results

Running `scs reproduce --out results/` generates:
- `results/tables/`: CSV and Markdown tables (`table1_task_inventory`, `table2_reference_costs_premium`, `table5_structural_ols`, `table6_probit`, `table7_frontier_ranking`, `table7b_validation`, `table8_gender_exposure`, `table9_policy_levers`, `appendix_a_coupling_dp`).
- `results/figures/`: `fig1_task_space_3d.png`, `fig2_frontier_ranking.png`, `fig3_premium_and_shift.png`, `fig4_gender_exposure.png`, `fig5_frontier_over_time.png`.
- `results/summary.md`: High-level replication summary.

## Note on the 36-Cell Dataset Reconstruction

The first version of the paper reports the 12-task inventory, stratum multipliers, Table 5 OLS parameter estimates ($R^2 = 0.9978$ and $0.9713$), Table 6 probit coefficients, and summary statistics across the 36 task-stratum cells (mean adoption $40.1\%$, SD $26.8\%$, min $2\%$, max $92\%$), **but does not release the raw 36-cell cost and adoption table**.

Accordingly, `scs/data/reconstruct.py` (fixed seed `20261130`) constructs a deterministic, documented 36-cell dataset (`scs/data/cells_36_reconstructed.csv`) matching the published structural linear predictors, residual $R^2$ dispersion, and stratum ordering. **Re-estimated regression coefficients (Tables 5 and 6) on this reconstructed dataset will be close to, rather than identical to, the paper's published regression tables**, whereas all analytic results computed from published parameters ($R_i$, $\psi$, exposure counts/workers/women, policy $\Delta\psi$, premium decomposition, Spearman validation, and DP solutions) reproduce **exactly**.

## Data Provenance

The task-level values in `tasks.csv` have this status:

| Column | Status |
|---|---|
| `x`, `y`, `z`, `wage_grade` | Authors' assumptions |
| `monthly_wage_bdt_2026` | Draft 2026 wage schedule, not final |
| `observed_adoption`, `female_share`, `workforce_share`, `historical_rank` | Authors' estimates with no published source (withdrawn) |

The other calibration inputs draw on these sources. [`scs_paper/`](scs_paper/) gives the status of every input used in the revised paper.

| Source | Coverage in Calibration | URL |
|---|---|---|
| **MiB / BRAC CED** | Factory census, firm-size strata and female share by firm size | <https://mappedinbangladesh.org/> |
| **BLF 2025** | RMG labour conditions and subcontracting/workforce benchmarks | <https://www.blfbd.com/> |
| **iFactory 2026** | Machine benchmarks. Its adoption figures cover three technologies and are not the task-level values used here | <https://ifactory.com.bd/> |
| **Minimum Wage Board** | Statutory monthly entry wages (2013–2023 gazettes) and the draft 2026 grade wages | <https://mwb.mole.gov.bd/> |
| **BERC** | Industrial retail grid electricity tariff (12.73 BDT/kWh) | <https://berc.gov.bd/> |
| **GWTime** | Diesel backup / BESS energy cost benchmark (36.00 BDT/kWh) | <https://www.globalpetrolprices.com/Bangladesh/diesel_prices/> |
| **World Bank ES 2022** | Power outage frequency (~26/month) and incidence (71.35% of firms) | <https://www.enterprisesurveys.org/en/data/exploreeconomies/2022/bangladesh> |
| **NBR / Bizmend** | Import duty & Total Tax Incidence (TTI) on machinery and spare parts | <https://nbr.gov.bd/> |
| **TBS / EIB 2024** | RMG export, competitiveness, and automation adoption indicators | <https://www.tbsnews.net/> |
| **ETI / GIZ 2023** | Female participation by broad process. It is not the source of the task-level shares or of the 53.6% and 2.253M totals used here | <https://www.ethicaltrade.org/> |

## Limitations

1. **Static cost-substitution assumption**: The baseline frontier treats tasks independently before adding Appendix A sequential coupling $\kappa$ in the Bellman DP module.
2. **Reconstructed 36-cell panel**: Because cell-level firm observations are not published, `cells_36_reconstructed.csv` is synthetic-from-moments and should not be cited as raw survey microdata.
3. **Linear drift extrapolation**: Projections to 2031 assume constant drift $d\psi/dt = +0.074/\text{yr}$ ($+4.5\%$ real wage growth and $-3.0\%$ hardware cost decline).

## Citation

```bibtex
@article{prince2026mapping,
  title   = {Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry},
  author  = {Prince, Golam Kuadir Khan and Tabassum, Sadia and Jahan, Mirza Khursed},
  year    = {2026},
  note    = {Replication package: scs-model v0.1.0}
}
```
