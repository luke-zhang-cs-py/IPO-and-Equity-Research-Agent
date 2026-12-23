# Bot health

Run `20261223T020003Z-daily-03509e` at 2026-12-23T02:00:03Z, data through the 2026-12-22 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=MRK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MRNA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MRSH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MRVL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MSCI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MSFT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MSI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MTB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MTD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MU, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NCLH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NDAQ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NDSN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NEE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NEM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NFLX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NKE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NOC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NOW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NRG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NSC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NTAP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NTRS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NUE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W52: base_rate Brier 0.2462 (n=503); model Brier 0.2454 (n=503); random_walk Brier 0.2500 (n=503)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
