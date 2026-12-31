# Bot health

Run `20261231T012659Z-edgar-f6af6d` at 2026-12-31T01:26:59Z, data through the 2026-12-30 session. **Status: failing.**

## Coverage

- Universe: 503 symbols; 503 with prices; 234 current.
- Missing tickers (no prices at all): none
- Stale: A, AAPL, ABBV, ABNB, ABT, ACGL, ACN, ADBE, ADI, ADM, ADP, ADSK, AEE, AEP, AFL, AIG, AIZ, AJG, AKAM, ALB, ALGN, ALL, ALLE, AMAT, AMCR
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 3; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 13
- staleness: 271

Errors (first 20):

- staleness A: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AAPL: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ABBV: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ABNB: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ABT: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ACGL: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ACN: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ADBE: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ADI: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ADM: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ADP: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ADSK: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AEE: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AEP: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AFL: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AIG: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AIZ: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AJG: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness AKAM: newest bar 2026-12-28, 2 trading days behind 2026-12-30
- staleness ALB: newest bar 2026-12-28, 2 trading days behind 2026-12-30

## Sources this run

- edgar_skipped: reason=SEC_USER_AGENT is not set; EDGAR asks every caller for "Name email"

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W53: base_rate Brier 0.2507 (n=737); model Brier 0.2489 (n=737); random_walk Brier 0.2500 (n=737)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
- **stock: calibration drift: expected calibration error 0.127 over the last 3 periods (limit 0.10)**
