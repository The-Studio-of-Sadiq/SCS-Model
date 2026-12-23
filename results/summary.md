# SCS Model Replication Report

- **Normal vector n**: `(-0.1395, 0.1768, 0.11759999999999998)`
- **RBTC condition (Eq. 3)**: `delta1 - eta1 = 0.1768`, `delta2 - eta2 = 0.1176` (holds: `True`)
- **Joint RBTC Wald chi2 (reconstructed 36 cells)**: `1417.81` (p = `1.34e-308`)
- **Benchmark medium c_bar_A**: `$9.81/h` vs DC `$7.50/h` (premium `$2.31/h`, `+30.8%`)

**Data status.** Task-level adoption, female share, workforce share and rank are the authors' estimates with no published source. They have been withdrawn from the revised paper. Results that use them are not empirical evidence: the matching columns of Tables 1 and 7, Tables 6, 7b and 8, Appendix A, and the colours and bubble sizes in Figures 1, 3 and 4, and the worker totals in Figure 5. Task scores and cost slopes are assumptions.

## Generated Tables

- `table1_task_inventory`: `tables/table1_task_inventory.csv`, `tables/table1_task_inventory.md`
- `table2_reference_costs_premium`: `tables/table2_reference_costs_premium.csv`, `tables/table2_reference_costs_premium.md`
- `table5_structural_ols`: `tables/table5_structural_ols.csv`, `tables/table5_structural_ols.md`
- `table6_probit`: `tables/table6_probit.csv`, `tables/table6_probit.md`
- `table7_frontier_ranking`: `tables/table7_frontier_ranking.csv`, `tables/table7_frontier_ranking.md`
- `table7b_validation`: `tables/table7b_validation.csv`, `tables/table7b_validation.md`
- `table8_gender_exposure`: `tables/table8_gender_exposure.csv`, `tables/table8_gender_exposure.md`
- `table9_policy_levers`: `tables/table9_policy_levers.csv`, `tables/table9_policy_levers.md`
- `appendix_a_coupling_dp`: `tables/appendix_a_coupling_dp.csv`, `tables/appendix_a_coupling_dp.md`

## Generated Figures

- `fig1_task_space_3d`: `figures/fig1_task_space_3d.png`
- `fig2_frontier_ranking`: `figures/fig2_frontier_ranking.png`
- `fig3_premium_and_shift`: `figures/fig3_premium_and_shift.png`
- `fig4_gender_exposure`: `figures/fig4_gender_exposure.png`
- `fig5_frontier_over_time`: `figures/fig5_frontier_over_time.png`
