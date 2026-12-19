# Bot health

Run `20261219T010428Z-daily-2cc398` at 2026-12-19T01:04:28Z, data through the 2026-12-18 session. **Status: degraded.**

## Coverage

- Universe: 503 symbols; 503 with prices; 503 current.
- Missing tickers (no prices at all): none
- Stale: none
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 3; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 13
- staleness: 1

## Sources this run

- leavers_missing_prices: n=3, symbols=['ABC', 'ANTM', 'BLL']
- reconcile_unavailable: symbol=GNRC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GOOG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GOOGL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GPC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GPN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GRMN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=GWW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HAL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HAS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HBAN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HCA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HIG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HII, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HLT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HON, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HONA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HOOD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HPE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HPQ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HRL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HSIC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HST, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HSY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=HUBB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W51: base_rate Brier 0.2478 (n=1509); model Brier 0.2464 (n=1509); random_walk Brier 0.2500 (n=1509)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
