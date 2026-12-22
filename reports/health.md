# Bot health

Run `20261222T030840Z-daily-1eace9` at 2026-12-22T03:08:40Z, data through the 2026-12-21 session. **Status: degraded.**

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
- staleness: 2

## Sources this run

- leavers_missing_prices: n=3, symbols=['ABC', 'ANTM', 'BLL']
- reconcile_unavailable: symbol=LULU, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=LUV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=LVS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=LYB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=LYV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MAA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MAR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MAS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MCD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MCHP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MCK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MCO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MDLZ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MDT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MET, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=META, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MGM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MKC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MLM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MMM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MNST, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MOS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MPC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=MPWR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W52: base_rate Brier 0.2462 (n=503); model Brier 0.2454 (n=503); random_walk Brier 0.2500 (n=503)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
