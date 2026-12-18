# Bot health

Run `20261218T212656Z-edgar-1cacd8` at 2026-12-18T21:26:56Z, data through the 2026-12-18 session. **Status: failing.**

## Coverage

- Universe: 503 symbols; 503 with prices; 0 current.
- Missing tickers (no prices at all): none
- Stale: A, AAPL, ABBV, ABNB, ABT, ACGL, ACN, ADBE, ADI, ADM, ADP, ADSK, AEE, AEP, AFL, AIG, AIZ, AJG, AKAM, ALB, ALGN, ALL, ALLE, AMAT, AMCR
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 3; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 13
- staleness: 504

Errors (first 20):

- staleness A: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AAPL: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ABBV: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ABNB: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ABT: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ACGL: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ACN: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ADBE: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ADI: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ADM: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ADP: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ADSK: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AEE: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AEP: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AFL: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AIG: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AIZ: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AJG: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness AKAM: newest bar 2026-12-16, 2 trading days behind 2026-12-18
- staleness ALB: newest bar 2026-12-16, 2 trading days behind 2026-12-18

## Sources this run

- edgar_skipped: reason=SEC_USER_AGENT is not set; EDGAR asks every caller for "Name email"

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
