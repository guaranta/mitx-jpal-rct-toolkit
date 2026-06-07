"""JPAL 102x Power Analysis Calculator — Streamlit MVP."""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from jpal_rct.power import (  # noqa: E402
    adjusted_effect,
    cluster_sample_size,
    icc_from_data,
    mde_from_budget,
    sample_size_individual,
)

st.set_page_config(page_title="JPAL RCT Toolkit", layout="wide")
st.title("JPAL 102x — Power Analysis Calculator")

tab1, tab2, tab3 = st.tabs(["Individual RCT", "Budget MDE", "Cluster RCT"])

with tab1:
    st.header("Sample size (two-sample t-test)")
    std_dev = st.number_input("Standard deviation (σ)", value=1.0, min_value=0.01)
    effect_frac = st.slider("Effect size (fraction of σ)", 0.01, 0.5, 1 / 15, 0.01)
    alpha = st.number_input("α", value=0.05, format="%.3f")
    power = st.slider("Power (1-β)", 0.5, 0.99, 0.80, 0.01)
    take_up = st.slider("Take-up rate", 0.1, 1.0, 1.0, 0.05)

    effect = adjusted_effect(effect_frac * std_dev, take_up) / std_dev
    result = sample_size_individual(effect, alpha, power)
    st.metric("Sample size per group", result.sample_size_per_group)
    st.metric("Total sample", result.total_sample)
    st.caption(f"Effect size (adjusted): {effect:.4f}σ")

with tab2:
    st.header("MDE given fixed budget")
    total_n = st.number_input("Total participants", value=5000, min_value=10)
    std_dev2 = st.number_input("σ (budget tab)", value=1.0, min_value=0.01, key="std2")
    mde = mde_from_budget(int(total_n), std_dev2)
    st.metric("Minimum detectable effect", f"{mde:.4f}")
    st.caption("Smallest effect detectable with given N at 80% power, α=0.05")

with tab3:
    st.header("Cluster RCT adjustment")
    data_path = Path(__file__).resolve().parents[1] / "data" / "balsakhi_baseline.xlsx"
    if data_path.exists():
        data = pd.read_excel(data_path)
        icc_est = icc_from_data(
            data["pre_mathnorm"].values, data["schoolid"].values
        )
        st.metric("ICC (Balsakhi baseline)", f"{icc_est:.4f}")
    else:
        icc_est = st.number_input("ICC (manual)", value=0.05, format="%.4f")

    ind_n = st.number_input("Individual RCT n (total)", value=3474, min_value=10)
    cluster_size = st.number_input("Avg cluster size", value=30, min_value=2)
    adj_n = cluster_sample_size(int(ind_n), icc_est, cluster_size)
    st.metric("Cluster-adjusted total n", adj_n)
    deff = 1 + (cluster_size - 1) * icc_est
    st.caption(f"Design effect (DEFF): {deff:.2f}")
