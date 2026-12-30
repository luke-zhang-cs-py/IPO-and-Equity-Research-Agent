# Tracking: the paper bot against the market, 2026-01-02 to 2026-12-29

Updated 2026-12-30 02:51 UTC by `python evaluation/tracker.py`; every run is a line in `track.json`. The bot is the paper replay (a breakout signal on 30 large caps, every guardrail on, fills from daily bars); this measures how its account moves with the market, not whether it has an edge.

| | Account | SPY |
|---|---|---|
| Return | +8.33% | +7.77% |
| Worst drawdown | -8.22% | -11.62% |

Over 249 trading days: daily correlation with SPY 0.589 (95% CI 0.488 to 0.684), beta 0.348 (95% CI 0.279 to 0.423), tracking error +12.83% a year, average daily return against SPY's -0.29% a year (95% CI -25.45% to +25.73%). Intervals resample the days 1,000 times; an interval that spans zero is no evidence either way.

## Trend accordance

Invested on days SPY was above its 200-day average: 76.0% on average (214 days); below it: 70.2% (35 days). By regime: bull: 76.3% (168 d) | drawdown: 67.1% (4 d) | ordinary: 73.3% (77 d).

## Execution

110 signals: monitor: price deviation 48 (43.6%), filled 38 (34.5%), blocked: exposure 17 (15.5%), monitor: stoploss guard 6 (5.5%), monitor: cooldown 1 (0.9%). Fill rate of planned shares 100.0%; mean slippage from the signal's price -0.035%; 25 stops hit.

Look-ahead check on the signal: 0 found in 30 sampled days.
