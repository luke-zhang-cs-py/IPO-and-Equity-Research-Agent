# Bot health

Run `20261210T101503Z-daily-040166` at 2026-12-10T10:15:03Z, data through the 2026-12-09 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WTW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WYNN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=XEL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=XOM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=XYL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=XYZ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=YUM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ZBH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ZBRA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ZTS, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W50: base_rate Brier 0.2548 (n=1505); model Brier 0.2529 (n=1505); random_walk Brier 0.2500 (n=1505)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
