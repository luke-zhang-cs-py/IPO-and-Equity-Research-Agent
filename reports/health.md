# Bot health

Run `20261203T212437Z-daily-46f6a9` at 2026-12-03T21:24:37Z, data through the 2026-12-03 session. **Status: degraded.**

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
- staleness: 2

## Sources this run

- leavers_missing_prices: n=3, symbols=['ABC', 'ANTM', 'BLL']
- treasury_failed: year=2026, error=not_found: 404 from home.treasury.gov
- reconcile_unavailable: symbol=NUE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NVDA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NVR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NWS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NWSA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=NXPI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=O, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ODFL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=OKE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=OKTA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=OMC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ON, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ORCL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ORLY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=OTIS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=OXY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=P, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PANW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PAYX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PCAR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PCG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PEG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PEP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PFE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PFG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=PG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W49: base_rate Brier 0.2536 (n=1006); model Brier 0.2530 (n=1006); random_walk Brier 0.2500 (n=1006)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
