"""The NYSE list behind the demo's picker (docs/app/nyse.json) and the SIC-to-sector map that builds it."""
import json
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import build_nyse  # noqa: E402

DATA = json.loads((ROOT / "docs" / "app" / "nyse.json").read_text(encoding="utf-8"))


def test_sic_codes_map_to_sectors():
    cases = {"2834": "Health Care", 3841: "Health Care", 8062: "Health Care", 7372: "Technology", 3674: "Technology",
             6021: "Financials", 6798: "Real Estate", 6512: "Real Estate", 1311: "Energy", 2911: "Energy", 4911: "Utilities",
             4953: "Industrials", 3711: "Consumer Discretionary", 3721: "Industrials", 2080: "Consumer Staples",
             2844: "Consumer Staples", 5411: "Consumer Staples", 5331: "Consumer Discretionary", 4813: "Communication",
             2711: "Communication", 2800: "Materials", 1040: "Materials", 9995: "Other", None: "Other", "": "Other"}
    for sic, want in cases.items():
        assert build_nyse.sic_sector(sic) == want, (sic, build_nyse.sic_sector(sic), want)


def test_industry_names_are_unescaped_and_readable():
    assert build_nyse.industry("FIRE, MARINE &amp;amp; CASUALTY INSURANCE") == "Fire, Marine & Casualty Insurance"
    assert build_nyse.industry("SERVICES-PREPACKAGED SOFTWARE") == "Services-Prepackaged Software"
    assert build_nyse.industry(None) == ""


def test_every_sector_the_map_can_give_is_a_known_one():
    assert {s for _, _, s in build_nyse.SIC_RANGES} | {"Other"} <= set(build_nyse.SECTORS)
    for code in range(0, 10000, 7):
        assert build_nyse.sic_sector(code) in build_nyse.SECTORS


def test_a_failed_lookup_is_retried_next_run_not_cached():
    calls = {}

    def lookup(cik):
        calls[cik] = calls.get(cik, 0) + 1
        if cik == 2:
            raise OSError("throttled")
        return [str(6000 + cik), "SOME INDUSTRY"]

    cache = {}
    failed = build_nyse.look_up_all([1, 2, 3], lookup, cache, interval=0, workers=2, retries=3, backoff=0)
    assert failed == [2] and set(cache) == {"1", "3"} and calls[2] == 3       # three tries, then left for the next run
    assert build_nyse.look_up_all([2], lambda cik: ["6798", "REIT"], cache, interval=0, backoff=0) == []
    assert cache["2"] == ["6798", "REIT"]


def test_rows_are_sorted_with_sector_and_readable_industry():
    fields = {"cik": 0, "name": 1, "ticker": 2}
    rows = build_nyse.rows_for([[7, "Zed Co", "ZED"], [5, "Abc Inc", "ABC"], [9, "No Sic", "NOS"]], fields,
                               {"7": ["4911", "ELECTRIC SERVICES"], "5": ["7372", "SERVICES-PREPACKAGED SOFTWARE"]})
    assert rows == [["ABC", "Abc Inc", 5, "Technology", "Services-Prepackaged Software"], ["NOS", "No Sic", 9, "Other", ""],
                    ["ZED", "Zed Co", 7, "Utilities", "Electric Services"]]


def test_the_list_is_the_whole_nyse_and_well_formed():
    rows, f = DATA["rows"], {k: i for i, k in enumerate(DATA["fields"])}
    assert DATA["fields"][:5] == ["ticker", "name", "cik", "sector", "industry"] and DATA["as_of"]
    assert len(rows) > 2500                                    # the SEC lists about 3,300 NYSE tickers
    tickers = [r[f["ticker"]] for r in rows]
    assert tickers == sorted(tickers)
    assert all(isinstance(r[f["cik"]], int) and r[f["cik"]] > 0 and r[f["name"]] for r in rows)
    assert {r[f["sector"]] for r in rows} <= set(build_nyse.SECTORS)
    with_sector = sum(r[f["sector"]] != "Other" for r in rows)
    assert with_sector > 0.8 * len(rows)                        # nearly every operating company has a SIC code
    assert not any("&amp;" in r[f["industry"]].lower() for r in rows)
    by = {r[f["ticker"]]: r for r in rows}
    for t, sector in (("JPM", "Financials"), ("LLY", "Health Care"), ("XOM", "Energy")):
        assert t in by and by[t][f["sector"]] == sector, (t, by.get(t))


def test_the_published_list_carries_the_2026_year_end_baseline():
    rows, f, base = DATA["rows"], {k: i for i, k in enumerate(DATA["fields"])}, DATA["baseline"]
    day = base["date"]
    assert DATA["fields"] == build_nyse.FIELDS + build_nyse.BASELINE_FIELDS
    assert day == "2026-12-31" and base["source"] == build_nyse.BASELINE_SOURCE
    earliest = (build_nyse.dt.date.fromisoformat(day) - build_nyse.dt.timedelta(days=build_nyse.BASELINE_WINDOW)).isoformat()
    for r in rows:
        close, when, change, volume = (r[f[k]] for k in build_nyse.BASELINE_FIELDS)
        if close is None:                                           # no price: nothing else either
            assert when is None and change is None and volume is None, r
            continue
        assert close > 0 and earliest <= when <= day, r
        assert change is None or (isinstance(change, float) and change > -1), r
        assert volume is None or (isinstance(volume, int) and volume >= 0), r
    priced = sum(r[f["close"]] is not None for r in rows)
    on_day = sum(r[f["close_date"]] == day for r in rows)
    assert (base["priced"], base["closed_on_date"]) == (priced, on_day)     # the header agrees with the rows
    assert priced > 0.95 * len(rows) and on_day > 0.9 * len(rows)      # nearly every ticker traded that week
    by = {r[f["ticker"]]: r for r in rows}
    for t in ("JPM", "LLY", "XOM", "BRK-B"):                           # large caps: a close on the day itself
        assert by[t][f["close_date"]] == day and by[t][f["close"]] > 1, by[t]


def test_requests_start_an_interval_apart(monkeypatch):
    waits = []
    monkeypatch.setattr(build_nyse.time, "sleep", waits.append)                # nothing really waits
    cache = {}
    assert build_nyse.look_up_all([1, 2, 3], lambda cik: ["7372", "X"], cache, interval=10, workers=1) == []
    assert len(waits) == 2 and 0 < waits[0] <= 10 < waits[1] <= 20       # the first starts at once, then 10 s apart
    assert set(cache) == {"1", "2", "3"}


ATOM = ("<feed><company-info><assigned-sic>4911</assigned-sic>"
        "<assigned-sic-desc> ELECTRIC SERVICES </assigned-sic-desc></company-info></feed>")


def test_sic_of_reads_the_code_and_description_from_the_edgar_header():
    seen = []

    def get(url, headers):
        seen.append((url, headers))
        return ATOM
    assert build_nyse.sic_of(1234, get, {"User-Agent": "me x@y.z"}) == ["4911", "ELECTRIC SERVICES"]
    url, headers = seen[0]
    assert "CIK=0000001234&" in url and "output=atom" in url and headers == {"User-Agent": "me x@y.z"}
    assert build_nyse.sic_of(1, lambda url, headers: "<feed></feed>", {}) == [None, None]   # no SIC on file


@pytest.fixture
def sec(tmp_path, monkeypatch):
    """main() against a fake SEC: the ticker list and EDGAR headers come from dicts, the files go to tmp_path."""
    import ipo_bot
    import tools
    monkeypatch.setattr(build_nyse, "OUT", tmp_path / "nyse.json")
    monkeypatch.setattr(build_nyse, "CACHE", tmp_path / "bench_data" / "nyse_sic.json")
    monkeypatch.setattr(build_nyse.time, "sleep", lambda s: None)
    monkeypatch.setattr(ipo_bot, "load_env", lambda: None)
    monkeypatch.setattr(tools, "_sec_headers", lambda: {"User-Agent": "Test test@example.com"})
    tickers = {"fields": ["cik", "name", "ticker", "exchange"], "data": [
        [7, "Zed Co", "ZED", "NYSE"], [5, "Abc Inc", "ABC", "NYSE"], [5, "Abc Inc", "ABC-PA", "NYSE"],
        [9, "Nas Co", "NAS", "Nasdaq"], [11, "No Ticker", "", "NYSE"], [13, "Flaky Co", "FLK", "NYSE"]]}
    state = {"down": {13}, "asked": []}

    def get(url, headers):
        assert headers == {"User-Agent": "Test test@example.com"}
        if url.endswith("company_tickers_exchange.json"):
            return json.dumps(tickers)
        cik = int(re.search(r"CIK=(\d+)", url).group(1))
        state["asked"].append(cik)
        if cik in state["down"]:
            raise tools.ToolError("HTTP 503 from www.sec.gov")
        return {7: ATOM, 5: ATOM.replace("4911", "7372").replace("ELECTRIC SERVICES", "SERVICES-PREPACKAGED SOFTWARE"),
                13: ATOM.replace("4911", "6021").replace("ELECTRIC SERVICES", "NATIONAL COMMERCIAL BANKS")}[cik]
    monkeypatch.setattr(tools, "_get", get)
    return state


def test_main_writes_the_nyse_list_and_a_rerun_retries_only_what_failed(sec, tmp_path, capsys):
    build_nyse.main()
    out = capsys.readouterr().out
    assert "4 NYSE tickers, 3 companies; 3 to look up" in out                 # Nasdaq and the blank ticker are left out
    assert "1 companies could not be looked up" in out and "CIK 13: HTTP 503" in out
    assert sorted(sec["asked"]) == [5, 7, 13, 13, 13]                          # three tries for the one that is down
    data = json.loads((tmp_path / "nyse.json").read_text(encoding="utf-8"))
    assert data["fields"] == ["ticker", "name", "cik", "sector", "industry"] and data["as_of"]
    assert data["rows"] == [["ABC", "Abc Inc", 5, "Technology", "Services-Prepackaged Software"],
                            ["ABC-PA", "Abc Inc", 5, "Technology", "Services-Prepackaged Software"],
                            ["FLK", "Flaky Co", 13, "Other", ""],
                            ["ZED", "Zed Co", 7, "Utilities", "Electric Services"]]
    cache = json.loads((tmp_path / "bench_data" / "nyse_sic.json").read_text(encoding="utf-8"))
    assert cache == {"5": ["7372", "SERVICES-PREPACKAGED SOFTWARE"], "7": ["4911", "ELECTRIC SERVICES"]}
    sec["down"].clear()
    sec["asked"].clear()
    build_nyse.main()                                                          # the rerun starts from the cache
    out = capsys.readouterr().out
    assert "1 to look up" in out and "could not be looked up" not in out and sec["asked"] == [13]
    assert "4 tickers" in out
    rows = json.loads((tmp_path / "nyse.json").read_text(encoding="utf-8"))["rows"]
    assert ["FLK", "Flaky Co", 13, "Financials", "National Commercial Banks"] in rows


# ---- the baseline snapshot: each ticker's close on a date (--baseline), from Yahoo's daily bars ----

DAY = "2026-12-31"


def bar(date, close, volume=1000):
    return {"date": date, "close": close, "volume": volume}


def test_the_baseline_is_the_last_close_on_or_before_the_day_with_its_change_and_volume():
    bars = [bar("2026-12-30", 100.0, 900), bar("2026-12-31", 95.123456, 1200), bar("2027-01-02", 80.0)]
    assert build_nyse.baseline_of(bars, DAY) == [95.1235, DAY, -0.048765, 1200]        # the later bar is ignored
    assert build_nyse.baseline_of(list(reversed(bars)), DAY) == [95.1235, DAY, -0.048765, 1200]   # order-proof
    # an issue that didn't trade on the day: its last close, dated, so nobody mistakes it for the day's
    assert build_nyse.baseline_of([bar("2026-12-21", 0.4, 11)], DAY) == [0.4, "2026-12-21", None, 11]
    assert build_nyse.baseline_of([bar("2026-12-30", 0.0), bar("2026-12-31", 1.0, None)], DAY) == [1.0, DAY, None, None]
    assert build_nyse.baseline_of([bar("2027-01-02", 80.0)], DAY) == [None, None, None, None]
    assert build_nyse.baseline_of([], DAY) == [None, None, None, None]


def chart(*days_closes):
    """A Yahoo chart response with one bar per (ISO date, close): 14:30 UTC, the open in New York."""
    stamps = [int(build_nyse.dt.datetime.fromisoformat(d + "T14:30:00+00:00").timestamp()) for d, _ in days_closes]
    closes = [c for _, c in days_closes]
    return json.dumps({"chart": {"error": None, "result": [{
        "meta": {"gmtoffset": -18000}, "timestamp": stamps,
        "indicators": {"quote": [{"open": closes, "high": closes, "low": closes, "close": closes,
                                  "volume": [500] * len(closes)}]}}]}}).encode()


class FakeYahoo:
    """bot.http.Http for the baseline: a body per ticker, or an error (kind) raised `fails` times before answering."""

    def __init__(self, answers):
        self.answers, self.asked = answers, []

    def get(self, url):
        from bot.http import SourceError
        ticker = re.search(r"/chart/([^?]+)\?", url).group(1)
        self.asked.append(ticker)
        answer = self.answers[ticker]
        if isinstance(answer, tuple):                  # (kind, times): fail that many times, then answer
            kind, left, body = answer
            if left:
                self.answers[ticker] = (kind, left - 1, body)
                raise SourceError(kind, f"{kind} for {ticker}")
            return body
        if isinstance(answer, str):                    # an error kind, every time
            raise SourceError(answer, f"{answer} for {ticker}")
        return answer


def test_yahoo_lookup_reads_the_bars_through_the_bots_adapter():
    http = FakeYahoo({"JPM": chart(("2026-12-30", 308.22), ("2026-12-31", 305.29)), "GONE": "not_found",
                      "DOWN": "unreachable"})
    lookup = build_nyse.yahoo_lookup(http, DAY)
    assert lookup("JPM") == [305.29, DAY, -0.009506, 500]
    assert lookup("GONE") == [None, None, None, None]           # unknown to Yahoo: no price, and no point asking again
    with pytest.raises(Exception, match="unreachable"):         # anything else is retried by look_up_all
        lookup("DOWN")


def test_rows_gain_the_baseline_and_a_ticker_without_one_gets_nones():
    rows = [["ABC", "Abc Inc", 5, "Technology", "Software"], ["ZED", "Zed Co", 7, "Utilities", "Electric"]]
    assert build_nyse.with_baseline(rows, {"ABC": [10.0, DAY, 0.01, 5]}) == [
        ["ABC", "Abc Inc", 5, "Technology", "Software", 10.0, DAY, 0.01, 5],
        ["ZED", "Zed Co", 7, "Utilities", "Electric", None, None, None, None]]
    # rows that already carry an old baseline are cut back to their list fields first
    assert build_nyse.with_baseline([rows[0] + [1.0, "2025-12-31", 0.0, 1]], {})[0][5:] == [None] * 4


def test_the_file_carries_the_baseline_fields_only_with_a_baseline(tmp_path, monkeypatch):
    monkeypatch.setattr(build_nyse, "OUT", tmp_path / "nyse.json")
    plain = build_nyse.write([["ABC", "Abc Inc", 5, "Technology", "Software"]], "2026-10-07")
    assert plain["fields"] == build_nyse.FIELDS and "baseline" not in plain
    rows = [["ABC", "A", 5, "T", "S", 10.0, DAY, 0.01, 5], ["OLD", "O", 6, "T", "S", 2.0, "2026-12-29", None, 1],
            ["NOP", "N", 7, "T", "S", None, None, None, None]]
    doc = build_nyse.write(rows, "2026-10-07", {"date": DAY, "source": "test"})
    assert doc["fields"] == build_nyse.FIELDS + build_nyse.BASELINE_FIELDS
    assert doc["baseline"] == {"date": DAY, "source": "test", "priced": 2, "closed_on_date": 1}
    assert json.loads((tmp_path / "nyse.json").read_text(encoding="utf-8")) == doc


def test_add_baseline_prices_every_ticker_and_a_rerun_retries_only_what_failed(sec, tmp_path, capsys):
    build_nyse.main()                                               # the list first, as the SEC gives it
    sec["down"].clear()
    capsys.readouterr()
    http = FakeYahoo({"ABC": chart(("2026-12-30", 20.0), ("2026-12-31", 21.0)), "ABC-PA": chart(("2026-12-23", 25.0)),
                      "FLK": "rate_limited", "ZED": "not_found"})
    build_nyse.add_baseline(DAY, http=http)
    out = capsys.readouterr().out
    assert "4 NYSE tickers; 4 to look up for the 2026-12-31 baseline" in out
    assert "ticker FLK: rate_limited" in out and "1 tickers could not be read" in out
    assert http.asked.count("FLK") == 3                             # three tries, then left for the next run
    doc = json.loads((tmp_path / "nyse.json").read_text(encoding="utf-8"))
    by = {r[0]: r for r in doc["rows"]}
    assert by["ABC"][5:] == [21.0, DAY, 0.05, 500] and by["ABC-PA"][5:] == [25.0, "2026-12-23", None, 500]
    assert by["ZED"][5:] == [None] * 4 and by["FLK"][5:] == [None] * 4
    assert doc["baseline"]["priced"] == 2 and doc["baseline"]["closed_on_date"] == 1
    assert "2 of 4 tickers priced, 1 of them closing on 2026-12-31 itself" in out
    cache = json.loads((tmp_path / "bench_data" / f"nyse_baseline_{DAY}.json").read_text(encoding="utf-8"))
    assert set(cache) == {"ABC", "ABC-PA", "ZED"}                   # the one that failed isn't cached
    http = FakeYahoo({"FLK": chart(("2026-12-31", 8.0))})             # only FLK is asked for again
    build_nyse.add_baseline(DAY, http=http)
    assert http.asked == ["FLK"] and "1 to look up" in capsys.readouterr().out
    doc = json.loads((tmp_path / "nyse.json").read_text(encoding="utf-8"))
    assert {r[0]: r for r in doc["rows"]}["FLK"][5:] == [8.0, DAY, None, 500]
    with pytest.raises(ValueError):                                 # a malformed date stops before any request
        build_nyse.add_baseline("2026-13-31", http=FakeYahoo({}))


def test_a_rebuild_keeps_the_baseline_of_every_ticker_still_listed(sec, tmp_path, capsys):
    build_nyse.main()
    sec["down"].clear()
    build_nyse.add_baseline(DAY, http=FakeYahoo({t: chart(("2026-12-31", 9.0)) for t in ("ABC", "ABC-PA", "FLK", "ZED")}))
    build_nyse.main()                                               # the list again, from the SEC: prices kept
    doc = json.loads((tmp_path / "nyse.json").read_text(encoding="utf-8"))
    assert doc["fields"] == build_nyse.FIELDS + build_nyse.BASELINE_FIELDS and doc["baseline"]["date"] == DAY
    assert all(r[5:] == [9.0, DAY, None, 500] for r in doc["rows"]) and doc["baseline"]["priced"] == 4


def test_the_command_line_runs_the_baseline_and_the_real_client_is_the_bots(sec, tmp_path, monkeypatch, capsys):
    import bot.config
    import bot.http
    build_nyse.main()
    made = []

    class Http(FakeYahoo):                           # stands in for bot.http.Http: built from the bot's settings
        def __init__(self, cfg):
            made.append(cfg)
            super().__init__({t: "not_found" for t in ("ABC", "ABC-PA", "FLK", "ZED")})
    monkeypatch.setattr(bot.config, "settings", lambda: "the bot's settings")
    monkeypatch.setattr(bot.http, "Http", Http)
    build_nyse.main(["--baseline", DAY])
    assert made == ["the bot's settings"] and "0 of 4 tickers priced" in capsys.readouterr().out
