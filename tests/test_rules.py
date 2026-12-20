import numpy as np
import pandas as pd
import pytest

from ecb_tracker.rules import hp_output_gap, real_rate, taylor_rate


def test_real_rate_exact_fisher():
    # 2.5 % nominal, 3.7 % inflation -> (1.025 / 1.037 - 1) = -1.157 %
    assert real_rate(2.5, 3.7) == pytest.approx(-1.1572, abs=1e-4)
    # zero inflation -> real = nominal
    assert real_rate(3.0, 0.0) == pytest.approx(3.0)


def test_taylor_at_target_equals_neutral_nominal_rate():
    # pi on target and no output gap -> i = r* + pi*
    assert taylor_rate(2.0, 0.0, r_star=0.5) == pytest.approx(2.5)


def test_taylor_principle_rate_moves_more_than_inflation():
    # +1 pt of inflation -> +1.5 pt of policy rate (Taylor principle)
    low = taylor_rate(2.0, 0.0)
    high = taylor_rate(3.0, 0.0)
    assert high - low == pytest.approx(1.5)


def test_hp_gap_is_zero_on_pure_trend():
    idx = pd.period_range("2000Q1", periods=80, freq="Q").to_timestamp()
    gdp = pd.Series(np.exp(0.005 * np.arange(80)) * 100, index=idx)  # constant 0.5 % q/q growth
    gap = hp_output_gap(gdp)
    assert gap.abs().max() < 1e-6
