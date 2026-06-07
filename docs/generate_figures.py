"""Generate README figures for JPAL power analysis."""

from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.stats.power import TTestIndPower

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "src"))
from jpal_rct.power import cluster_deff, icc_from_data, sample_size_individual  # noqa: E402

# Power curve vs sample size
analysis = TTestIndPower()
effect = 0.067
ns = np.arange(100, 5000, 50)
powers = [analysis.power(effect_size=effect, nobs1=n, alpha=0.05, ratio=1) for n in ns]
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(ns, powers, color="#2563eb", lw=2)
ax.axhline(0.80, color="#94a3b8", ls="--", label="80% power")
r = sample_size_individual(effect)
ax.axvline(r.sample_size_per_group, color="#ef4444", ls=":", label=f"n/group = {r.sample_size_per_group}")
ax.set_xlabel("Sample size per group")
ax.set_ylabel("Power (1 − β)")
ax.set_title(f"Power curve — effect size d = {effect:.3f} (Balsakhi 1/15 σ)")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "power_curve.png", dpi=150)
plt.close()

# Cluster DEFF sensitivity
iccs = np.linspace(0, 0.3, 50)
m = 30
deffs = [cluster_deff(icc, m) for icc in iccs]
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(iccs, deffs, color="#7c3aed", lw=2)
data_path = ROOT / "data" / "balsakhi_baseline.xlsx"
if data_path.exists():
    data = pd.read_excel(data_path)
    icc_est = icc_from_data(data["pre_mathnorm"].values, data["schoolid"].values)
    ax.axvline(icc_est, color="#ef4444", ls="--", label=f"Balsakhi ICC = {icc_est:.4f}")
ax.set_xlabel("ICC")
ax.set_ylabel(f"DEFF (m={m})")
ax.set_title("Cluster design effect: DEFF = 1 + (m−1)·ICC")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "cluster_deff.png", dpi=150)
plt.close()

print(f"Saved 2 figures to {OUT}")
