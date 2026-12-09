# Tracking: the paper bot against the market, 2026-01-02 to 2026-12-08

Updated 2026-12-09 06:53 UTC by `python evaluation/tracker.py`; every run is a line in `track.json`. The bot is the paper replay (a breakout signal on 30 large caps, every guardrail on, fills from daily bars); this measures how its account moves with the market, not whether it has an edge.

| | Account | SPY |
|---|---|---|
| Return | +7.30% | +6.03% |
| Worst drawdown | -7.93% | -11.46% |

Over 235 trading days: daily correlation with SPY 0.563 (95% CI 0.459 to 0.663), beta 0.334 (95% CI 0.262 to 0.413), tracking error +12.78% a year, average daily return against SPY's +0.51% a year (95% CI -25.37% to +25.83%). Intervals resample the days 1,000 times; an interval that spans zero is no evidence either way.

## Trend accordance

Invested on days SPY was above its 200-day average: 76.1% on average (212 days); below it: 70.7% (23 days). By regime: bull: 76.3% (168 d) | drawdown: 62.7% (1 d) | ordinary: 73.9% (66 d).

## Execution

110 signals: monitor: price deviation 48 (43.6%), filled 38 (34.5%), blocked: exposure 17 (15.5%), monitor: stoploss guard 6 (5.5%), monitor: cooldown 1 (0.9%). Fill rate of planned shares 100.0%; mean slippage from the signal's price -0.035%; 23 stops hit.

Look-ahead check on the signal: 0 found in 30 sampled days.
