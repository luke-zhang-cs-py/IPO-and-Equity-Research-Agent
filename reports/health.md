# Bot health

Run `20261205T032814Z-daily-788402` at 2026-12-05T03:28:14Z, data through the 2026-12-04 session. **Status: degraded.**

## Coverage

- Universe: 501 symbols; 501 with prices; 501 current.
- Missing tickers (no prices at all): none
- Stale: none
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 3; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 12
- staleness: 1

## Sources this run

- leavers_missing_prices: n=3, symbols=['ABC', 'ANTM', 'BLL']
- reconcile_unavailable: symbol=PGR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PHM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PKG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PLD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PLTR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PNC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PNR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PNW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PODD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PPG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PPL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PRU, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PSA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PSX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PTC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PWR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PYPL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=Q, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=QCOM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=RCL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=RDDT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=REG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=REGN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=RF, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W49: base_rate Brier 0.2515 (n=1507); model Brier 0.2505 (n=1507); random_walk Brier 0.2500 (n=1507)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
