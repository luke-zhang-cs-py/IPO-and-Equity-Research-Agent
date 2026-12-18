# Bot health

Run `20261218T011802Z-daily-b91cfd` at 2026-12-18T01:18:02Z, data through the 2026-12-17 session. **Status: failing.**

## Coverage

- Universe: 503 symbols; 503 with prices; 486 current.
- Missing tickers (no prices at all): none
- Stale: ELV, EME, EMR, EOG, EQIX, EQT, ERIE, ES, ESS, ETN, ETR, EVRG, EW, EXC, EXE, EXPD, EXPE
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 3; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 13
- staleness: 18

Errors (first 20):

- staleness ELV: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EME: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EMR: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EOG: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EQIX: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EQT: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness ERIE: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness ES: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness ESS: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness ETN: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness ETR: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EVRG: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EW: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EXC: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EXE: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EXPD: newest bar 2026-12-15, 2 trading days behind 2026-12-17
- staleness EXPE: newest bar 2026-12-15, 2 trading days behind 2026-12-17

## Sources this run

- prices_failed: symbol=ELV, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EME, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EMR, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EOG, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EQIX, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EQT, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=ERIE, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=ES, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=ESS, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=ETN, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=ETR, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EVRG, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EW, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EXC, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EXE, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EXPD, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- prices_failed: symbol=EXPE, errors=[('yahoo', 'rate_limited: 429 from query1.finance.yahoo.com'), ('cboe', 'blocked: 403 from cdn.cboe.com')]
- leavers_missing_prices: n=3, symbols=['ABC', 'ANTM', 'BLL']
- reconcile_unavailable: symbol=FE, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FERG, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FFIV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FICO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FIS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FISV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FITB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FIX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FLEX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FOX, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FOXA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=FRT, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W51: base_rate Brier 0.2520 (n=989); model Brier 0.2580 (n=989); random_walk Brier 0.2500 (n=989)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
- **stock: the model's Brier was worse than the best baseline's in each of the last 3 periods**
- **stock: calibration drift: expected calibration error 0.110 over the last 3 periods (limit 0.10)**
