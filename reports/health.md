# Bot health

Run `20261203T105141Z-edgar-9d2760` at 2026-12-03T10:51:41Z, data through the 2026-12-02 session. **Status: failing.**

## Coverage

- Universe: 502 symbols; 502 with prices; 501 current.
- Missing tickers (no prices at all): none
- Stale: SNDK
- Missing trading days inside histories: 1 days over 1 symbols
- Missing fields in the last year of bars: none
- Delisted symbols kept: 2; membership history recorded from 2026-10-09T01:51:19Z (earlier backtests use the membership seen then).

## Checks

- missing_days: 1
- moves: 12
- staleness: 3

Errors (first 20):

- staleness SNDK: newest bar 2026-11-19, 8 trading days behind 2026-12-02

## Sources this run

- edgar_skipped: reason=SEC_USER_AGENT is not set; EDGAR asks every caller for "Name email"

## IPO pipeline

- 0 first-time IPO deals of 0 registrants; by status: none
- 0 with an offer price read, 0 with a first trade.
- EDGAR daily index read through not yet; backfill reached not started.

## Live tracking

- stock, 2026-W49: base_rate Brier 0.2536 (n=1004); model Brier 0.2530 (n=1004); random_walk Brier 0.2500 (n=1004)
- ipo: no resolved predictions yet
- stock model stock-2026-12-02-6d4db04939, shrinkage 0.8
