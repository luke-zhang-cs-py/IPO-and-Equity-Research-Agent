# Bot health

Run `20261215T155744Z-daily-49b177` at 2026-12-15T15:57:44Z, data through the 2026-12-14 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=COIN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=COO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=COP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=COR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=COST, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CPAY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CPRT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CPT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CRH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CRL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CRM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CRWD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CSCO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CSGP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CSX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CTAS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CTSH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CVNA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CVS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=CVX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=D, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DAL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DASH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DDOG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=SPX, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W51: base_rate Brier 0.2582 (n=503); model Brier 0.2698 (n=503); random_walk Brier 0.2500 (n=503)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
- **stock: the model's Brier was worse than the best baseline's in each of the last 3 periods**
- **stock: calibration drift: expected calibration error 0.130 over the last 3 periods (limit 0.10)**
