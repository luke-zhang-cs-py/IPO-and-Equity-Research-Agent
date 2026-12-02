# Bot health

Run `20261202T062217Z-edgar-a43055` at 2026-12-02T06:22:17Z, data through the 2026-12-01 session. **Status: failing.**

## Coverage

- Universe: 503 symbols; 503 with prices; 488 current.
- Missing tickers (no prices at all): none
- Stale: A, AAPL, ABBV, ABNB, ABT, ACGL, ACN, ADBE, ADI, ADM, ADP, ADSK, AEE, AEP, SNDK
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 1; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 12
- staleness: 17

Errors (first 20):

- staleness A: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness AAPL: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ABBV: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ABNB: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ABT: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ACGL: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ACN: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ADBE: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ADI: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ADM: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ADP: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness ADSK: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness AEE: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness AEP: newest bar 2026-11-27, 2 trading days behind 2026-12-01
- staleness SNDK: newest bar 2026-11-19, 7 trading days behind 2026-12-01

## Sources this run

- edgar_skipped: reason=SEC_USER_AGENT is not set; EDGAR asks every caller for "Name email"

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W49: base_rate Brier 0.2552 (n=488); model Brier 0.2502 (n=488); random_walk Brier 0.2500 (n=488)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
