# Bot health

Run `20261209T063212Z-daily-341bdc` at 2026-12-09T06:32:12Z, data through the 2026-12-08 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=VLO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VLTO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VMC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VMRK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VRSK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VRSN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VRT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VRTX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VST, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VTR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VTRS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VYLR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VZ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WAB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WAT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WDAY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WDC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WEC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WELL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WFC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WMB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WMT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WRB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WSM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=WST, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W50: base_rate Brier 0.2557 (n=1002); model Brier 0.2529 (n=1002); random_walk Brier 0.2500 (n=1002)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
