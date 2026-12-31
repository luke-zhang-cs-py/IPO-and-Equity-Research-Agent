# Bot health

Run `20261231T021912Z-daily-492700` at 2026-12-31T02:19:12Z, data through the 2026-12-30 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=A, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AAPL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ABBV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ABNB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ABT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ACGL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ACN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ADBE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ADI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ADM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ADP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ADSK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AEE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AEP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AES, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AFL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AIG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AIZ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AJG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AKAM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ALB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ALGN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ALL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ALLE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AMAT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=AMCR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W53: base_rate Brier 0.2515 (n=1006); model Brier 0.2484 (n=1006); random_walk Brier 0.2500 (n=1006)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
- **stock: calibration drift: expected calibration error 0.117 over the last 3 periods (limit 0.10)**
