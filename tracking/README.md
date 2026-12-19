# Tracking: the paper bot against the market, 2026-01-02 to 2026-12-17

Updated 2026-12-19 01:27 UTC by `python evaluation/tracker.py`; every run is a line in `track.json`. The bot is the paper replay (a breakout signal on 30 large caps, every guardrail on, fills from daily bars); this measures how its account moves with the market, not whether it has an edge.

| | Account | SPY |
|---|---|---|
| Return | +4.81% | +5.27% |
| Worst drawdown | -8.22% | -11.62% |

Over 242 trading days: daily correlation with SPY 0.587 (95% CI 0.477 to 0.682), beta 0.345 (95% CI 0.273 to 0.416), tracking error +12.96% a year, average daily return against SPY's -1.30% a year (95% CI -27.19% to +24.64%). Intervals resample the days 1,000 times; an interval that spans zero is no evidence either way.

## Trend accordance

Invested on days SPY was above its 200-day average: 76.1% on average (212 days); below it: 70.3% (30 days). By regime: bull: 76.3% (168 d) | drawdown: 67.1% (4 d) | ordinary: 73.6% (70 d).

## Execution

110 signals: monitor: price deviation 48 (43.6%), filled 38 (34.5%), blocked: exposure 17 (15.5%), monitor: stoploss guard 6 (5.5%), monitor: cooldown 1 (0.9%). Fill rate of planned shares 100.0%; mean slippage from the signal's price -0.035%; 25 stops hit.

Look-ahead check on the signal: 0 found in 30 sampled days.
