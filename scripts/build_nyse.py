"""Rebuild docs/app/nyse.json: every NYSE ticker the SEC lists, with its company, CIK and a sector from its SIC code.

    python scripts/build_nyse.py                          # the list, from the SEC
    python scripts/build_nyse.py --baseline 2026-12-31    # add each ticker's close on that date: the baseline snapshot
    python scripts/build_nyse.py --overrides              # apply scripts/nyse_overrides.json alone, offline

Sources are the SEC's own (public domain): company_tickers_exchange.json for the tickers and exchange, and each
company's EDGAR header for its SIC code. Needs SEC_USER_AGENT in .env. About 2,600 small requests, six at a time but
under the SEC's fair-access limit of 10 a second; finished companies are cached in bench_data/, so a rerun picks up
where it stopped.

The SEC lists no prices. --baseline adds them from Yahoo's daily bars, through the keyless bot's own adapter and
polite client (bot/adapters/yahoo.py, bot/http.py: no key, 2 requests a second, about half an hour for the list): for
each ticker the last close on or before the date, the date of that close (an illiquid issue may last have traded days
earlier), its change from the close before, and that day's volume. A ticker Yahoo doesn't know gets no price. Finished
tickers are cached in bench_data/ too, and a rebuild of the list keeps the baseline of every ticker still on it.

scripts/nyse_overrides.json holds what was reviewed by hand, and every build applies it: "categories", a sector and
industry for a ticker the SIC map gets wrong (a closed-end fund has no SIC at all, so it would be Other); "yahoo_symbols",
the spelling Yahoo uses for a ticker it doesn't know by the SEC's (a warrant, unit or right), which --baseline looks up
again each run; and "notes", why a ticker has no close on the baseline date, or only an earlier one, shown in the app.
"""
import argparse
import concurrent.futures
import datetime as dt
import html
import json
import pathlib
import re
import sys
import threading
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))          # the keyless bot (bot/), whose Yahoo adapter reads the baseline

OUT = ROOT / "docs" / "app" / "nyse.json"
OVERRIDES = ROOT / "scripts" / "nyse_overrides.json"
CACHE = ROOT / "bench_data" / "nyse_sic.json"
SOURCE = ("SEC company_tickers_exchange.json and EDGAR company headers (SIC); sector mapped from SIC, with reviewed "
          "corrections from scripts/nyse_overrides.json")
FIELDS = ["ticker", "name", "cik", "sector", "industry"]
BASELINE_FIELDS = ["close", "close_date", "change", "volume"]
BASELINE_SOURCE = "Yahoo Finance daily bars (bot/adapters/yahoo.py): the last close on or before the date"
BASELINE_WINDOW = 31       # calendar days read back from the date: an illiquid issue can go weeks without a trade
SEC_INTERVAL = 0.125       # seconds between request starts: 8 a second, under the SEC's fair-access limit of 10
YAHOO_INTERVAL = 0.5       # Yahoo publishes no limit: 2 a second, the rate the bot reads it at
SECTORS = ["Technology", "Health Care", "Financials", "Real Estate", "Energy", "Materials", "Industrials",
           "Consumer Discretionary", "Consumer Staples", "Communication", "Utilities", "Other"]

# SIC ranges to a sector, most specific first. An approximation: SIC predates today's sector schemes.
SIC_RANGES = [
    (2830, 2836, "Health Care"), (3841, 3851, "Health Care"), (8000, 8099, "Health Care"), (5120, 5129, "Health Care"),
    (2840, 2844, "Consumer Staples"), (5140, 5149, "Consumer Staples"), (5400, 5499, "Consumer Staples"), (5910, 5912, "Consumer Staples"),
    (3570, 3579, "Technology"), (3600, 3629, "Technology"), (3640, 3699, "Technology"), (3820, 3829, "Technology"), (7370, 7379, "Technology"),
    (3630, 3639, "Consumer Discretionary"), (3710, 3719, "Consumer Discretionary"), (3750, 3799, "Consumer Discretionary"),
    (7310, 7319, "Communication"), (2700, 2799, "Communication"), (4800, 4899, "Communication"), (7800, 7899, "Communication"),
    (4950, 4959, "Industrials"), (6798, 6798, "Real Estate"), (6500, 6553, "Real Estate"),
    (1200, 1399, "Energy"), (2900, 2999, "Energy"),
    (100, 999, "Consumer Staples"), (1000, 1099, "Materials"), (1400, 1499, "Materials"), (1500, 1799, "Industrials"),
    (2000, 2199, "Consumer Staples"), (2200, 2399, "Consumer Discretionary"), (2400, 2499, "Materials"),
    (2500, 2599, "Consumer Discretionary"), (2600, 2699, "Materials"), (2800, 2899, "Materials"),
    (3000, 3199, "Consumer Discretionary"), (3200, 3399, "Materials"), (3400, 3899, "Industrials"),
    (3900, 3999, "Consumer Discretionary"), (4000, 4799, "Industrials"), (4900, 4999, "Utilities"),
    (5000, 5199, "Industrials"), (5200, 5999, "Consumer Discretionary"), (6000, 6799, "Financials"),
    (7000, 7299, "Consumer Discretionary"), (7300, 7399, "Industrials"), (7500, 7599, "Consumer Discretionary"),
    (7900, 7999, "Consumer Discretionary"), (8200, 8299, "Consumer Discretionary"), (8100, 8999, "Industrials"),
]


def sic_sector(sic):
    """The sector for a SIC code (a string or number); Other when there is none or it is 9995/9999 (non-operating)."""
    try:
        code = int(sic)
    except (TypeError, ValueError):
        return "Other"
    for lo, hi, sector in SIC_RANGES:
        if lo <= code <= hi:
            return sector
    return "Other"


def industry(desc):
    """The SIC description as a readable name: the SEC escapes its ampersands twice ("&amp;amp;") and writes in capitals."""
    text = html.unescape(html.unescape(desc or "")).strip().replace("FILED MACHINERY", "FIELD MACHINERY")   # the SEC's typo
    return re.sub(r"\b([A-Za-z])([A-Za-z']*)", lambda m: m.group(1).upper() + m.group(2).lower(), text)


def sic_of(cik, get, headers):
    url = ("https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=%010d&type=&dateb=&owner=include&count=1&output=atom" % cik)
    text = get(url, headers)
    code = re.search(r"<assigned-sic>(\d+)</assigned-sic>", text)
    desc = re.search(r"<assigned-sic-desc>(.*?)</assigned-sic-desc>", text)
    return [code.group(1) if code else None, desc.group(1).strip() if desc else None]


def look_up_all(ciks, lookup, cache, save=lambda: None, interval=SEC_INTERVAL, workers=6, retries=3, backoff=2.0,
                label="CIK"):
    """Fill cache[str(cik)] with lookup(cik) for each CIK (or other key, named by `label` in the log), a few at a
    time, starting requests `interval` apart.

    A CIK whose every try fails is returned in the failed list and left out of the cache, so the next run retries it.
    save() is called every 100 lookups and at the end, so an interrupted run keeps its progress.
    """
    lock, gate = threading.Lock(), {"next": 0.0}

    def one(cik):
        for attempt in range(retries):
            with lock:                   # requests start at least `interval` apart, across all threads
                wait = gate["next"] - time.monotonic()
                gate["next"] = max(gate["next"], time.monotonic()) + interval
            if wait > 0:
                time.sleep(wait)
            try:
                return cik, lookup(cik)
            except Exception as e:       # a throttled or failed request: wait and try again
                print(f"  {label} {cik}: {e}; retrying", flush=True)
                time.sleep(backoff * (1 + attempt))
        return cik, None

    failed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for n, (cik, sic) in enumerate(pool.map(one, ciks), 1):
            if sic is None:
                failed.append(cik)
            else:
                cache[str(cik)] = sic
            if n % 100 == 0 or n == len(ciks):
                save()
                print(f"  {n}/{len(ciks)}", flush=True)
    return failed


def rows_for(nyse, fields, cache):
    """The published rows, sorted by ticker: [ticker, name, cik, sector, industry]."""
    rows = []
    for r in nyse:
        sic, desc = cache.get(str(r[fields["cik"]]), [None, None])
        rows.append([r[fields["ticker"]], r[fields["name"]], r[fields["cik"]], sic_sector(sic), industry(desc)])
    return sorted(rows, key=lambda x: x[0])


def load_overrides(path=None):
    """scripts/nyse_overrides.json as {"categories", "yahoo_symbols", "notes"}, each {} when absent. A category naming a
    sector outside SECTORS, or without an industry, is refused: the app's sector menu is built from what the file says."""
    path = path or OVERRIDES
    doc = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    out = {k: doc.get(k) or {} for k in ("categories", "yahoo_symbols", "notes")}
    bad = sorted(t for t, c in out["categories"].items() if c.get("sector") not in SECTORS or not c.get("industry"))
    if bad:
        raise ValueError(f"{path.name}: a category needs one of the {len(SECTORS)} sectors and an industry: {bad}")
    return out


def with_categories(rows, categories):
    """The rows with each reviewed ticker's sector and industry in place of the SIC map's; the other fields as they were."""
    out = []
    for r in rows:
        c = categories.get(r[0])
        out.append(list(r[:3]) + [c["sector"], c["industry"]] + list(r[5:]) if c else list(r))
    return out


def baseline_of(bars, day):
    """[close, close_date, change, volume] from a ticker's daily bars: the last close on or before `day` (an ISO date),
    the date of that close, its change from the close before it (a fraction; None without an earlier bar) and that
    day's volume. All four are None when no bar falls on or before the day.

    A bar with a volume of 0 is not a trade: Yahoo repeats the last price on days nothing traded, and after a note is
    redeemed or a listing suspended it can keep doing so for weeks. Those bars are skipped, so the date is the day the
    issue last traded. A bar with no volume given at all is kept."""
    upto = sorted((b for b in bars if b["date"] <= day and b.get("close") is not None and b.get("volume") != 0),
                  key=lambda b: b["date"])
    if not upto:
        return [None] * len(BASELINE_FIELDS)
    last = upto[-1]
    before = upto[-2]["close"] if len(upto) > 1 else None
    change = round(last["close"] / before - 1, 6) if before else None
    volume = int(last["volume"]) if last.get("volume") is not None else None
    return [round(last["close"], 4), last["date"], change, volume]


def yahoo_lookup(http, day, symbols=None):
    """lookup(ticker) for look_up_all: the ticker's baseline from Yahoo's daily bars, read through the bot's adapter,
    under Yahoo's own spelling of it when `symbols` (the overrides' yahoo_symbols) has one.

    A ticker Yahoo doesn't know gets the all-None baseline, which is cached (asking again won't help); any other
    failure raises, so the ticker is retried and, if it keeps failing, left uncached for the next run."""
    from bot.adapters import yahoo
    from bot.http import SourceError
    end = dt.date.fromisoformat(day)
    start = end - dt.timedelta(days=BASELINE_WINDOW)

    def lookup(ticker):
        symbol = (symbols or {}).get(ticker, ticker)
        try:
            bars, _ = yahoo.parse(http.get(yahoo.url(symbol, start, end)), symbol)
        except SourceError as e:
            if e.kind == "not_found":
                return [None] * len(BASELINE_FIELDS)
            raise
        return baseline_of(bars, day)
    return lookup


def with_baseline(rows, baseline):
    """The rows' five list fields, then the four baseline values: baseline[ticker], or all None for one it lacks."""
    return [list(r[:len(FIELDS)]) + list(baseline.get(r[0]) or [None] * len(BASELINE_FIELDS)) for r in rows]


def write(rows, as_of, baseline=None, notes=None):
    """nyse.json: the list, and when a baseline is given (its date and source) the four baseline fields per row, with
    how many tickers have a price and how many closed on the date itself, counted from the rows being written; and
    the overrides' notes, for the tickers on the list, sorted."""
    doc = {"source": SOURCE, "as_of": as_of, "fields": FIELDS + (BASELINE_FIELDS if baseline else []), "rows": rows}
    listed = {r[0] for r in rows}
    kept = {t: n for t, n in sorted((notes or {}).items()) if t in listed}
    if kept:
        doc["notes"] = kept
    if baseline:
        day, close, close_date = baseline["date"], len(FIELDS), len(FIELDS) + 1
        doc["baseline"] = {"date": day, "source": baseline["source"],
                           "priced": sum(r[close] is not None for r in rows),
                           "closed_on_date": sum(r[close_date] == day for r in rows)}
    OUT.write_text(json.dumps(doc, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    return doc


def add_baseline(day, http=None):
    """Add `day`'s baseline snapshot to every ticker in nyse.json, looking up only those not cached yet."""
    dt.date.fromisoformat(day)                     # a malformed date stops here, before any request
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    rows = [r[:len(FIELDS)] for r in doc["rows"]]
    cache_file = CACHE.parent / f"nyse_baseline_{day}.json"      # beside the SIC cache, in bench_data/
    cache = json.loads(cache_file.read_text(encoding="utf-8")) if cache_file.exists() else {}
    overrides = load_overrides()
    symbols = overrides["yahoo_symbols"]
    todo = [r[0] for r in rows if r[0] not in cache or r[0] in symbols]   # an override is always read again
    print(f"{len(rows)} NYSE tickers; {len(todo)} to look up for the {day} baseline")
    if http is None:                               # the real network, through the bot's polite client
        from bot.config import settings
        from bot.http import Http
        http = Http(settings())
    cache_file.parent.mkdir(exist_ok=True)
    failed = look_up_all(todo, yahoo_lookup(http, day, symbols), cache, interval=YAHOO_INTERVAL, workers=4, label="ticker",
                         save=lambda: cache_file.write_text(json.dumps(cache), encoding="utf-8"))
    if failed:
        print(f"  {len(failed)} tickers could not be read and have no price this time; run again to retry them")
    rows = with_categories(with_baseline(rows, cache), overrides["categories"])
    meta = write(rows, doc["as_of"], {"date": day, "source": BASELINE_SOURCE}, overrides["notes"])["baseline"]
    print(f"{OUT} ({OUT.stat().st_size // 1024} KB): {meta['priced']} of {len(rows)} tickers priced, "
          f"{meta['closed_on_date']} of them closing on {day} itself")


def apply_overrides():
    """Apply scripts/nyse_overrides.json's categories and notes to nyse.json as it stands, with no request."""
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    overrides = load_overrides()
    rows = with_categories(doc["rows"], overrides["categories"])
    out = write(rows, doc["as_of"], doc.get("baseline"), overrides["notes"])
    changed = sum(a != b for a, b in zip(rows, doc["rows"]))
    print(f"{OUT}: {changed} tickers recategorised, {len(out.get('notes', {}))} notes")


def main(argv=()):
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--baseline", metavar="YYYY-MM-DD", help="add each ticker's close on or before this date")
    parser.add_argument("--overrides", action="store_true", help="only apply scripts/nyse_overrides.json, offline")
    args = parser.parse_args(list(argv))
    if args.baseline:
        return add_baseline(args.baseline)
    if args.overrides:
        return apply_overrides()
    import ipo_bot
    import tools
    ipo_bot.load_env()
    headers = tools._sec_headers()
    raw = json.loads(tools._get("https://www.sec.gov/files/company_tickers_exchange.json", headers))
    fields = {f: raw["fields"].index(f) for f in ("cik", "name", "ticker", "exchange")}
    nyse = [r for r in raw["data"] if r[fields["exchange"]] == "NYSE" and r[fields["ticker"]]]
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    todo = sorted({r[fields["cik"]] for r in nyse} - {int(k) for k in cache})
    print(f"{len(nyse)} NYSE tickers, {len({r[fields['cik']] for r in nyse})} companies; {len(todo)} to look up")
    CACHE.parent.mkdir(exist_ok=True)
    failed = look_up_all(todo, lambda cik: sic_of(cik, tools._get, headers), cache,
                         save=lambda: CACHE.write_text(json.dumps(cache), encoding="utf-8"))
    if failed:
        print(f"  {len(failed)} companies could not be looked up and have no sector this time; run again to retry them")
    overrides = load_overrides()
    rows = with_categories(rows_for(nyse, fields, cache), overrides["categories"])
    # A rebuild keeps the baseline snapshot of every ticker still listed; a new ticker has none until --baseline.
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    if old.get("baseline"):
        rows = with_baseline(rows, {r[0]: r[len(FIELDS):] for r in old["rows"]})
    write(rows, dt.date.today().isoformat(), old.get("baseline"), overrides["notes"])
    print(f"{OUT} ({OUT.stat().st_size // 1024} KB, {len(rows)} tickers)")


if __name__ == "__main__":
    main(sys.argv[1:])
