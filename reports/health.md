# Bot health

Run `20261216T094400Z-daily-5cb50b` at 2026-12-16T09:44:00Z, data through the 2026-12-15 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=DECK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DELL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DGX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DHI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DHR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DIS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DLR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DLTR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DOC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DOV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DOW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DPZ, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DRI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DTE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DUK, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DVA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DVN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=DXCM, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EBAY, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ECHO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ECL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ED, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EFX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EIX, error=blocked: 403 from cdn.cboe.com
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
