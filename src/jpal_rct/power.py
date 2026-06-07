"""Power analysis utilities — extracted from JPAL 102x Week 3."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from statsmodels.stats.power import TTestIndPower


@dataclass
class PowerResult:
    sample_size_per_group: int
    effect_size: float
    alpha: float
    power: float
    total_sample: int


def sample_size_individual(
    effect_size: float,
    alpha: float = 0.05,
    power: float = 0.80,
    ratio: float = 1.0,
) -> PowerResult:
    """Two-sample t-test sample size per group."""
    analysis = TTestIndPower()
    n = analysis.solve_power(
        effect_size=effect_size,
        alpha=alpha,
        power=power,
        ratio=ratio,
        alternative="two-sided",
    )
    n_rounded = math.ceil(n)
    return PowerResult(
        sample_size_per_group=n_rounded,
        effect_size=effect_size,
        alpha=alpha,
        power=power,
        total_sample=n_rounded + math.ceil(n_rounded * ratio),
    )


def mde_from_budget(
    total_n: int,
    std_dev: float,
    alpha: float = 0.05,
    power: float = 0.80,
    ratio: float = 1.0,
) -> float:
    """Minimum detectable effect given fixed total sample."""
    analysis = TTestIndPower()
    n_per_group = total_n / (1 + ratio)
    effect = analysis.solve_power(
        nobs1=n_per_group,
        alpha=alpha,
        power=power,
        ratio=ratio,
        alternative="two-sided",
    )
    return effect * std_dev


def adjusted_effect(effect: float, take_up_rate: float) -> float:
    """Adjust effect size for imperfect compliance/take-up."""
    return effect * take_up_rate


def cluster_deff(icc: float, cluster_size: float) -> float:
    """Design effect for cluster randomization: DEFF = 1 + (m-1)*ICC."""
    return 1 + (cluster_size - 1) * icc


def cluster_sample_size(
    individual_n: int,
    icc: float,
    avg_cluster_size: float,
) -> int:
    """Total sample adjusted for clustering."""
    deff = cluster_deff(icc, avg_cluster_size)
    return math.ceil(individual_n * deff)


def icc_from_data(values: np.ndarray, groups: np.ndarray) -> float:
    """Estimate intraclass correlation coefficient."""
    df = {"y": values, "g": groups}
    import pandas as pd

    data = pd.DataFrame(df)
    group_means = data.groupby("g")["y"].transform("mean")
    within_var = ((data["y"] - group_means) ** 2).mean()
    total_var = data["y"].var()
    if total_var == 0:
        return 0.0
    between_var = total_var - within_var
    m = data.groupby("g").size().mean()
    if m <= 1:
        return 0.0
    return max(0.0, between_var / (between_var + (m - 1) * within_var))
