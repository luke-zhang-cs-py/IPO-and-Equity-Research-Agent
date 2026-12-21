# Bot health

Run `20261221T031307Z-edgar-9a0f94` at 2026-12-21T03:13:07Z, data through the 2026-12-18 session. **Status: degraded.**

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

- edgar_skipped: reason=SEC_USER_AGENT is not set; EDGAR asks every caller for "Name email"

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W51: base_rate Brier 0.2478 (n=1509); model Brier 0.2464 (n=1509); random_walk Brier 0.2500 (n=1509)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
