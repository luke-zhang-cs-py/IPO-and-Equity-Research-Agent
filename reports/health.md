# Bot health

Run `20261218T153919Z-edgar-dda1e3` at 2026-12-18T15:39:19Z, data through the 2026-12-17 session. **Status: failing.**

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
