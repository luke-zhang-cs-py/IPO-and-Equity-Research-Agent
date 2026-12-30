# Bot health

Run `20261230T023134Z-daily-f3d5f5` at 2026-12-30T02:31:34Z, data through the 2026-12-29 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=WSM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WST, error=blocked: 403 from cdn.cboe.com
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

- stock, 2026-W53: base_rate Brier 0.2507 (n=737); model Brier 0.2489 (n=737); random_walk Brier 0.2500 (n=737)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
- **stock: calibration drift: expected calibration error 0.127 over the last 3 periods (limit 0.10)**
