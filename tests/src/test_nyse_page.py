"""The demo's NYSE picker with its baseline snapshot (docs/app/index.html and nyse.json), in a browser.

Choosing a ticker shows its profile: company, sector, the SEC link, and the baseline line, the close on the snapshot
date (dated when the issue last traded earlier, or "no close" when Yahoo has none), the day's change and volume.
Price now starts from that close. A list without a baseline keeps the old wording and asks for a price. Needs
Playwright's Chromium and skips without it; the pages are served through Playwright's routing (no socket), and any
other request is answered with an empty body, so nothing leaves the machine.
"""
import json
import mimetypes
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
DATA = json.loads((DOCS / "app" / "nyse.json").read_text(encoding="utf-8"))
F = {k: i for i, k in enumerate(DATA["fields"])}
BASE = "http://ipo.test/"


@pytest.fixture(scope="module")
def browser():
    sync_api = pytest.importorskip("playwright.sync_api")
    pw = sync_api.sync_playwright().start()
    try:
        b = pw.chromium.launch()
    except Exception as e:                       # Playwright without its browser
        pw.stop()
        pytest.skip("Chromium for Playwright is not installed: %s" % str(e).splitlines()[0])
    yield b
    b.close()
    pw.stop()


def open_app(browser, nyse=None):
    """The demo, with nyse.json as committed or, given `nyse`, that document instead."""
    def serve(route):
        url = route.request.url
        if not url.startswith(BASE):
            return route.fulfill(status=200, body="", content_type="text/plain")
        f = DOCS / url[len(BASE):].split("?")[0].split("#")[0]
        f = f / "index.html" if f.is_dir() else f
        if nyse is not None and f.name == "nyse.json":
            return route.fulfill(status=200, body=json.dumps(nyse), content_type="application/json")
        if not f.is_file():
            return route.fulfill(status=404, body="")
        return route.fulfill(status=200, body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0])
    ctx = browser.new_context(viewport={"width": 1280, "height": 900})
    ctx.route("**/*", serve)
    page = ctx.new_page()
    page.errors = []
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    page.on("console", lambda m: page.errors.append(m.text) if m.type == "error" else None)
    page.goto(BASE + "app/")
    page.wait_for_function("() => document.querySelectorAll('#nyse-list li').length > 0")
    return ctx, page


def pick(page, ticker):
    page.fill("#nyse-q", ticker)
    page.press("#nyse-q", "Enter")                  # the exact ticker sorts first
    return page.inner_text("#picked"), page.input_value("#pj-price")


def row_where(test):
    return next(r for r in DATA["rows"] if test(r))


def money(x):
    return "$" + format(x, ",.2f")


def test_a_profile_shows_its_baseline_and_price_now_starts_from_it(browser):
    day = DATA["baseline"]["date"]
    on_day = row_where(lambda r: r[F["ticker"]] == "JPM")
    earlier = row_where(lambda r: r[F["close"]] is not None and r[F["close_date"]] != day)
    none = row_where(lambda r: r[F["close"]] is None)
    ctx, page = open_app(browser)
    try:
        assert page.inner_text("#nyse-count").endswith("CLOSES " + day)
        card, price = pick(page, "JPM")
        assert on_day[F["close_date"]] == day
        assert f"Baseline {day}: close {money(on_day[F['close']])}" in card and "on the day" in card
        assert "last traded" not in card and "volume " in card
        assert float(price) == on_day[F["close"]]                   # Price now starts from the baseline
        assert money(on_day[F["close"]]) in page.inner_text("#nyse-list li:first-child small")
        card, price = pick(page, earlier[F["ticker"]])
        assert f"(last traded {earlier[F['close_date']]})" in card and float(price) == earlier[F["close"]]
        card, price = pick(page, none[F["ticker"]])
        assert f"No close on or before {day} for this ticker" in card and price == ""
        assert not page.errors, page.errors
    finally:
        ctx.close()


def test_a_list_without_a_baseline_asks_for_the_price(browser):
    plain = {k: v for k, v in DATA.items() if k != "baseline"}
    plain["fields"] = DATA["fields"][:5]
    plain["rows"] = [r[:5] for r in DATA["rows"]]
    ctx, page = open_app(browser, plain)
    try:
        assert "CLOSES" not in page.inner_text("#nyse-count")
        card, price = pick(page, "JPM")
        assert "The SEC lists no prices: enter today's price" in card and price == ""
        assert "$" not in page.inner_text("#nyse-list li:first-child small")
        assert not page.errors, page.errors
    finally:
        ctx.close()
