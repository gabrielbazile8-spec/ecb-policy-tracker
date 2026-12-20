# ECB Policy Tracker: is the ECB too tight or too loose?

*[Version française](README.fr.md)*

A small, reproducible study comparing the **ECB deposit facility rate** with **Taylor-rule benchmarks** and the **real policy rate**, 1999 to today. It uses official euro-area data downloaded directly from the [ECB Data Portal](https://data.ecb.europa.eu).

![ECB deposit rate vs Taylor rule](figures/taylor_vs_ecb.png)

## Question
A Taylor rule gives a simple benchmark for the policy rate given inflation and economic slack:

$$ i^{rule} = r^* + \pi + 0.5\,(\pi - \pi^*) + 0.5\,\text{gap} $$

- $\pi$: inflation, y/y (core HICP in the baseline, headline as a variant)
- $\pi^* = 2\%$: the ECB's symmetric target
- gap: output gap, % of potential GDP
- $r^*$: the neutral real rate. It cannot be observed, so I show a **range from 0 % to 1 %** instead of a single number.

The coefficient on inflation is 1.5 > 1 (the *Taylor principle*): the nominal rate must move more than inflation for the *real* rate to rise.

## Key findings (full table in [`results/summary.md`](results/summary.md))
| Period | Avg deposit rate | Avg Taylor rate (core, r* = 0.5 %) | Avg deviation |
|---|---|---|---|
| 1999-2007 | 2.01 % | 1.89 % | +0.13 pt |
| 2008-2014 | 0.59 % | 1.27 % | −0.67 pt |
| 2015-2021 | −0.40 % | 0.98 % | −1.38 pt |
| 2022-2023 | 1.77 % | 6.69 % | **−4.92 pt** |
| 2024-today | 2.72 % | 3.32 % | −0.59 pt |

1. **Pre-2008, the ECB was close to a Taylor rule** (average deviation +0.1 pt).
2. **After 2008, policy was persistently looser than the rule.** The rule never goes far below zero, but the ECB added negative rates and asset purchases (QE). Those purchases are not captured by the short rate.
3. **2022 was the biggest miss**: in October 2022 the deposit rate was about **7 pt below** the benchmark. The ECB started hiking in July 2022, well after inflation took off.
4. **The real deposit rate was negative in 72 % of months since 1999.** It turned positive again in 2024, then fell back to about −1.2 % in Sep 2026 as headline inflation picked up (3.8 %).
5. **Latest reading (Sep 2026, last month with all data):** with core inflation at 2.5 % and a roughly closed output gap, the rule gives **2.6 %-3.6 %** depending on r* (3.1 % for r* = 0.5 %). The deposit rate was 2.50 %, at the bottom of that range. The ECB has since raised it to **2.75 %, effective 23 Dec 2026** ([ECB key rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html)), which moves it closer to the rule. On headline inflation the rule is much higher (5.1 %). Which inflation measure to use is a real question for the Governing Council.

![Real rate](figures/real_rate.png)

## Data (all official, ECB Data Portal)
| Series | Key |
|---|---|
| Deposit facility rate | `FM.D.U2.EUR.4F.KR.DFR.LEV` |
| HICP headline, y/y | `HICP.M.U2.N.000000.4D0.ANR` |
| HICP excl. energy, food, alcohol & tobacco, y/y | `HICP.M.U2.N.XEF000.4D0.ANR` |
| Real GDP, euro area, chain-linked, SA | `MNA.Q.Y.I10.W2.S1.S1.B.B1GQ._Z._Z._Z.EUR.LR.N` |

## Method and limitations
- **Output gap:** Hodrick-Prescott filter (λ = 1600) on log real GDP. It is simple and transparent, but it suffers from **end-point bias**: the latest gap estimates get revised as new data arrive. It also produces the sharp Covid swing of 2020, when the rule briefly gives −6 %. That swing is an artefact of a supply shock, not a recommendation.
- **The rule ignores the balance sheet** (QE, TLTROs), forward guidance and the effective lower bound. A rule rate below 0 % says "ease more", not "cut to −6 %".
- **r\* is uncertain.** That is why a range is shown.
- The real rate is **ex post** (it uses past inflation). An ex-ante measure would use inflation expectations, for example SPF or inflation swaps.

## Reproduce
```bash
uv sync
uv run pytest -q          # unit tests (Fisher, Taylor principle, HP filter)
uv run python analysis.py # writes figures/ and results/summary.md (cached data in data/; add --refresh to download fresh data)
```

## Next steps
- Ex-ante real rate using the ECB Survey of Professional Forecasters
- A "shadow rate" to account for QE in 2015-2021
- Estimate the ECB's own reaction function with a regression instead of fixed coefficients
