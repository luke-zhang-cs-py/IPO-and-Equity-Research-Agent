# Bot health

Run `20270102T023006Z-daily-c1a32a` at 2027-01-02T02:30:06Z, data through the 2026-12-31 session. **Status: degraded.**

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
- treasury_failed: year=2027, error=not_found: 404 from home.treasury.gov
- reconcile_unavailable: symbol=AMD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AME, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AMGN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AMP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AMT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AMZN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ANET, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AON, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AOS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=APA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=APD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=APH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=APO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=APP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=APTV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ARE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ARES, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ATO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AVGO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AVY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AWK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AXON, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AXP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AZO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=BA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=BAC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W53: base_rate Brier 0.2582 (n=2012); model Brier 0.2478 (n=2012); random_walk Brier 0.2500 (n=2012)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
