"""Download official series from the ECB Data Portal (https://data.ecb.europa.eu).

Every series is fetched straight from the ECB's public SDMX API, so the
analysis can be reproduced by anyone without an API key.
"""
from __future__ import annotations

from io import StringIO

import pandas as pd
import requests

API = "https://data-api.ecb.europa.eu/service/data"

# Series keys (dataflow/key) used in the project.
SERIES = {
    "deposit_rate": "FM/D.U2.EUR.4F.KR.DFR.LEV",  # ECB deposit facility rate, % (daily)
    "hicp": "HICP/M.U2.N.000000.4D0.ANR",  # HICP headline inflation, euro area, % y/y
    "core_hicp": "HICP/M.U2.N.XEF000.4D0.ANR",  # HICP excl. energy, food, alcohol & tobacco, % y/y
    "real_gdp": "MNA/Q.Y.I10.W2.S1.S1.B.B1GQ._Z._Z._Z.EUR.LR.N",  # real GDP, euro area (changing composition), chain-linked, SA
}


def source_url(name: str) -> str:
    flow, key = SERIES[name].split("/", 1)
    return f"https://data.ecb.europa.eu/data/datasets/{flow}/{flow}.{key}"


def fetch(name: str) -> pd.Series:
    """Return the series as a pandas Series indexed by period start date."""
    url = f"{API}/{SERIES[name]}?format=csvdata&detail=dataonly"
    resp = requests.get(url, timeout=60)
    resp.raise_for_status()
    df = pd.read_csv(StringIO(resp.text))
    periods = df["TIME_PERIOD"].astype(str)
    if periods.str.contains("Q").any():
        index = pd.PeriodIndex(periods, freq="Q").to_timestamp()
    else:
        index = pd.to_datetime(periods)
    out = pd.Series(df["OBS_VALUE"].to_numpy(dtype=float), index=index, name=name)
    return out.dropna().sort_index()


def monthly_dataset() -> pd.DataFrame:
    """Monthly panel: policy rate (end of month), headline & core inflation, output gap."""
    from .rules import hp_output_gap

    rate = fetch("deposit_rate").resample("MS").last()
    hicp = fetch("hicp")
    core = fetch("core_hicp")
    gap_q = hp_output_gap(fetch("real_gdp"))
    # Quarterly gap -> monthly by holding each quarter's value for its 3 months.
    gap_m = gap_q.resample("MS").ffill()
    gap_m = gap_m.reindex(pd.date_range(gap_q.index[0], gap_q.index[-1] + pd.offsets.MonthBegin(2), freq="MS")).ffill()
    df = pd.concat({"rate": rate, "hicp": hicp, "core": core, "gap": gap_m}, axis=1)
    return df.dropna(subset=["rate", "hicp", "core"])
