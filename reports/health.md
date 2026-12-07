# Bot health

Run `20261207T175554Z-edgar-179461` at 2026-12-07T17:55:54Z, data through the 2026-12-04 session. **Status: degraded.**

## Coverage

- Universe: 501 symbols; 501 with prices; 501 current.
- Missing tickers (no prices at all): none
- Stale: none
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 3; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 12
- staleness: 1

## Sources this run

- edgar_skipped: reason=SEC_USER_AGENT is not set; EDGAR asks every caller for "Name email"

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W49: base_rate Brier 0.2515 (n=1507); model Brier 0.2505 (n=1507); random_walk Brier 0.2500 (n=1507)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
