# Bot health

Run `20261208T072810Z-daily-51bb41` at 2026-12-08T07:28:10Z, data through the 2026-12-07 session. **Status: degraded.**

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
- reconcile_unavailable: symbol=TPR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TRGP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TRMB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TROW, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TRV, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TSCO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TSLA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TSN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TTWO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TWLO, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TXN, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TXT, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=TYL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UAL, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UBER, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UDR, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UHS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=ULTA, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UNH, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UNP, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=UPS, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=URI, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=USB, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=V, error=blocked: 403 from cdn.cboe.com
- reconcile_unavailable: symbol=VEEV, error=blocked: 403 from cdn.cboe.com

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W50: base_rate Brier 0.2600 (n=501); model Brier 0.2519 (n=501); random_walk Brier 0.2500 (n=501)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
