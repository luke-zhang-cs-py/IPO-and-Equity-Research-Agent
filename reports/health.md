# Bot health

Run `20261217T020700Z-daily-231d1b` at 2026-12-17T02:07:00Z, data through the 2026-12-16 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=EL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ELV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EME, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EMR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EOG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EQIX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EQT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ERIE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ES, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ESS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ETN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ETR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EVRG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EXC, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EXE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EXPD, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EXPE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=EXR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=F, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FANG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FAST, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FCX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FDS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FDX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FDXF, error=blocked: 403 from cdn.cboe.com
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
