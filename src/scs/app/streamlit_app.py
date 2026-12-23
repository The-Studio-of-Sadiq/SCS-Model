"""Interactive Streamlit explorer for the Static Cost Substitution (SCS) RMG model."""

from __future__ import annotations

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from scs.app.model import evaluate_app_scenario
from scs.costs import automation_premium_decomposition
from scs.params import PremiumComponents, StratumName

st.set_page_config(page_title="SCS RMG Automation Frontier", layout="wide")
st.title("Mapping the Automation Frontier: Bangladesh RMG (SCS Model)")
st.caption(
    "Interactive counterfactual explorer for the Static Cost Substitution (SCS) framework."
)

with st.sidebar:
    st.header("Regime & Factor Prices")
    stratum: StratumName = st.selectbox("Firm Size Stratum", ["small", "medium", "large"], index=1)
    year = st.slider("Target Year", min_value=2023, max_value=2035, value=2026, step=1)
    sigma = st.slider(
        "Probit Noise Scale (sigma)", min_value=0.0, max_value=2.0, value=1.0, step=0.1
    )

    st.subheader("Labour & FX")
    entry_wage_bdt = st.slider("Monthly Entry Wage (BDT)", 12_500, 30_000, 17_000, step=500)
    bdt_per_usd = st.slider("Exchange Rate (BDT / USD)", 105.0, 145.0, 122.81, step=0.5)

    st.subheader("Bangladesh Automation Premium (USD/h)")
    c_mp_duty = st.slider("Capital import duty/TTI", 0.0, 1.20, 0.78, step=0.02)
    c_mi_infra = st.slider("Floor & 3-phase infra", 0.0, 0.80, 0.42, step=0.02)
    c_ht_lit = st.slider("Digital literacy training", 0.0, 0.70, 0.35, step=0.02)
    c_t_bd = st.slider("Transition friction", 0.0, 0.60, 0.30, step=0.02)
    c_ec_gen = st.slider("Diesel outage backup", 0.0, 0.50, 0.24, step=0.02)
    c_rm_duty = st.slider("Spare-parts TTI", 0.0, 0.50, 0.22, step=0.02)

premium = PremiumComponents(
    c_MP_duty=c_mp_duty,
    c_MI_infra=c_mi_infra,
    c_HT_lit=c_ht_lit,
    c_T_bd=c_t_bd,
    c_EC_gen=c_ec_gen,
    c_RM_duty=c_rm_duty,
)
scenario = evaluate_app_scenario(
    stratum=stratum,
    year=year,
    sigma=sigma,
    entry_wage_bdt=float(entry_wage_bdt),
    bdt_per_usd=float(bdt_per_usd),
    premium=premium,
)
ref = scenario.ref
psi_eff = scenario.psi_eff
classified = scenario.classified
exp = scenario.exposure

col1, col2, col3, col4 = st.columns(4)
col1.metric("Frontier Offset psi", f"{psi_eff:+.4f}")
col2.metric("Tasks Exposed", f"{exp['n_tasks_exposed']} / 12")
col3.metric(
    "Workers Exposed",
    f"{exp['workers_exposed_m']:.3f}M ({exp['workers_exposed_pct']:.1f}%)",
)
col4.metric(
    "Women Exposed",
    f"{exp['women_exposed_m']:.3f}M ({exp['women_exposed_pct_of_female']:.1f}%)",
)

left, right = st.columns(2)
with left:
    sorted_df = classified.sort_values("R_i")
    fig_bar = px.bar(
        sorted_df,
        x="R_i",
        y="name",
        orientation="h",
        color="automatable",
        title="Task Automation Index (R_i) vs. Frontier (psi)",
        color_discrete_map={True: "#1b7837", False: "#762a83"},
    )
    fig_bar.add_vline(x=psi_eff, line_dash="dash", line_color="red", annotation_text="psi")
    st.plotly_chart(fig_bar, use_container_width=True)

with right:
    prem_df = automation_premium_decomposition(ref)
    prem_parts = prem_df[prem_df["component"] != "TOTAL_PREMIUM"]
    fig_prem = go.Figure(
        go.Bar(
            x=prem_parts["usd_per_h"],
            y=prem_parts["component"],
            orientation="h",
            marker_color="#e66101",
        )
    )
    fig_prem.update_layout(
        title=f"Bangladesh Automation Premium: ${ref.premium.total:.2f}/h "
        f"(c_bar_A = ${ref.c_bar_A:.2f}/h)"
    )
    st.plotly_chart(fig_prem, use_container_width=True)

st.subheader("Task-Level Classification & Threshold Years")
display_cols = [
    "task_id",
    "name",
    "stage",
    "R_i",
    "automatable",
    "probit_p",
    "t_star",
    "workforce_share",
    "female_share",
]
st.dataframe(classified.sort_values("R_i")[display_cols], use_container_width=True)
st.caption(
    "Workforce and female shares are the authors' estimates with no published source, "
    "so exposure totals are illustrative. Task scores are assumptions."
)
