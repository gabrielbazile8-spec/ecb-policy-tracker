"""Policy-rate benchmarks: real rate (Fisher) and Taylor rule."""
from __future__ import annotations

import numpy as np
import pandas as pd
from statsmodels.tsa.filters.hp_filter import hpfilter


def real_rate(nominal_pct, inflation_pct):
    """Exact Fisher real rate, in %: (1 + i) / (1 + pi) - 1."""
    i = np.asarray(nominal_pct, dtype=float) / 100
    pi = np.asarray(inflation_pct, dtype=float) / 100
    return ((1 + i) / (1 + pi) - 1) * 100


def taylor_rate(inflation_pct, output_gap_pct, r_star=0.5, pi_target=2.0, a_pi=0.5, a_y=0.5):
    """Taylor (1993) rule, in %.

    i = r* + pi + a_pi * (pi - pi*) + a_y * gap

    r_star    : neutral real rate (%), an unobservable assumption, so test several values
    pi_target : ECB target, 2 % symmetric since the 2021 strategy review
    a_pi, a_y : reaction coefficients (Taylor's original 0.5 / 0.5)
    """
    pi = np.asarray(inflation_pct, dtype=float)
    gap = np.asarray(output_gap_pct, dtype=float)
    return r_star + pi + a_pi * (pi - pi_target) + a_y * gap


def hp_output_gap(real_gdp: pd.Series, lamb: float = 1600) -> pd.Series:
    """Output gap (% of potential) = 100 * (log GDP - HP trend of log GDP).

    Caveat: the HP filter is two-sided, so the last observations are revised as
    new data arrive (end-point bias). Recent gap estimates are the least reliable.
    """
    log_gdp = np.log(real_gdp.astype(float))
    cycle, _trend = hpfilter(log_gdp, lamb=lamb)
    return (cycle * 100).rename("output_gap")
