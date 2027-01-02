"""The demo's NYSE picker with its baseline snapshot (docs/app/index.html and nyse.json), in a browser.

Choosing a ticker shows its profile: company, sector, the SEC link, and the baseline line, the close on the snapshot
date (dated when the issue last traded earlier, or "no close" when Yahoo has none), the day's change and volume.
Price now starts from that close and a TEMPLATE's cases and stop from it, so the chart is drawn at once; the page
opens that way on JPM. A list without a baseline keeps the old wording, asks for a price and opens on the example
memo, and anything typed before the list arrives is never overwritten. Needs
Playwright's Chromium and skips without it; the pages are served through Playwright's routing (no socket), and any
other request is answered with an empty body, so nothing leaves the machine.
"""
import json
import math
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


HOLD_LIST = """(() => {          // nyse.json waits until window.releaseList() is called
  const real = window.fetch; let release; const gate = new Promise((r) => { release = r; });
  window.releaseList = release;
  window.fetch = (u, o) => String(u).includes("nyse.json") ? gate.then(() => real(u, o)) : real(u, o);
})();"""


def open_app(browser, nyse=None, hold=False):
    """The demo, with nyse.json as committed or, given `nyse`, that document instead. hold: the list isn't fetched
    until the test calls window.releaseList(), and the page isn't waited for."""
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
    if hold:
        page.add_init_script(HOLD_LIST)
    page.goto(BASE + "app/")
    if not hold:
        page.wait_for_function("() => document.querySelectorAll('#nyse-list li').length > 0")
    return ctx, page


def projection(page):
    """What the projection holds: its subject, price, stop, cases, the TEMPLATE mark and whether a chart is drawn."""
    return page.evaluate("""() => ({ tick: document.getElementById('tick').textContent,
      price: document.getElementById('pj-price').value, stop: document.getElementById('pj-stop').value,
      cases: ['bull', 'base', 'bear'].map((c) => [document.getElementById('pj-' + c + '-v').value,
                                                  document.getElementById('pj-' + c + '-p').value]),
      template: !document.getElementById('tpl').hidden, chart: !!document.querySelector('#fan svg'),
      focus: document.activeElement && document.activeElement.id })""")


def round2(x):
    return math.floor(x * 100 + 0.5) / 100                  # IpoCore.round2: Math.round, halves up


def template_of(close):
    """The page's TEMPLATE applied to a close: (bull, base, bear) as (value, probability), and the stop at 85%."""
    return [(round2(close * m), p) for m, p in ((1.40, 25), (1.08, 50), (0.70, 25))], round2(close * 0.85)


def cases_of(proj):
    return [(float(v), int(p)) if v else ("", int(p)) for v, p in proj["cases"]]


def pick(page, ticker):
    page.fill("#nyse-q", ticker)
    page.press("#nyse-q", "Enter")                  # the exact ticker sorts first
    return page.inner_text("#picked"), page.input_value("#pj-price")


def row_where(test):
    return next(r for r in DATA["rows"] if test(r))


def money(x):
    return "$" + format(x, ",.2f")


CHART = "() => !!document.querySelector('#fan svg')"
PROMPT = "() => !!document.querySelector('#fan .prompt')"


def test_the_page_opens_on_jpm_at_its_baseline_with_a_templates_chart(browser):
    day, jpm = DATA["baseline"]["date"], row_where(lambda r: r[F["ticker"]] == "JPM")
    ctx, page = open_app(browser)
    try:
        page.wait_for_function("() => document.getElementById('tick').textContent === 'JPM'")
        page.wait_for_function(CHART)
        p = projection(page)
        cases, stop = template_of(jpm[F["close"]])
        assert float(p["price"]) == jpm[F["close"]] and cases_of(p) == cases and float(p["stop"]) == stop
        assert p["template"] and p["chart"]                          # marked TEMPLATE, and drawn at once
        assert p["focus"] != "pj-price"                              # opening on it doesn't take the focus
        assert f"Baseline {day}: close {money(jpm[F['close']])}" in page.inner_text("#picked")
        assert not page.errors, page.errors
    finally:
        ctx.close()


def test_a_profile_shows_its_baseline_and_a_template_from_it(browser):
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
        assert page.evaluate("() => document.activeElement.id") == "pj-price"   # a chosen one takes the focus
        card, price = pick(page, earlier[F["ticker"]])
        page.wait_for_function(f"() => document.getElementById('tick').textContent === {json.dumps(earlier[F['ticker']])}")
        page.wait_for_function(CHART)
        assert f"(last traded {earlier[F['close_date']]})" in card and float(price) == earlier[F["close"]]
        p = projection(page)
        assert cases_of(p) == template_of(earlier[F["close"]])[0] and p["template"]
        card, price = pick(page, none[F["ticker"]])                  # no close: nothing to start a template from
        page.wait_for_function(PROMPT)
        p = projection(page)
        assert f"No close on or before {day} for this ticker" in card and price == ""
        assert cases_of(p) == [("", 25), ("", 50), ("", 25)] and not p["template"] and not p["chart"]
        assert f"Enter {none[F['ticker']]}'s price" in page.inner_text("#fan")
        assert not page.errors, page.errors
    finally:
        ctx.close()


def test_a_ticker_without_a_year_end_close_says_why(browser):
    day, notes = DATA["baseline"]["date"], {t: n.rstrip(".") for t, n in DATA["notes"].items()}
    gone = row_where(lambda r: r[F["close"]] is None and r[F["ticker"]] in notes)
    late = row_where(lambda r: r[F["close"]] is not None and r[F["close_date"]] != day and r[F["ticker"]] in notes)
    quiet = row_where(lambda r: r[F["close"]] is not None and r[F["close_date"]] != day and r[F["ticker"]] not in notes)
    ctx, page = open_app(browser)
    try:
        card, price = pick(page, gone[F["ticker"]])
        assert f"No close on or before {day} for this ticker ({notes[gone[F['ticker']]]}):" in card and price == ""
        card, _ = pick(page, late[F["ticker"]])
        assert f"(last traded {late[F['close_date']]}; {notes[late[F['ticker']]]})" in card
        card, _ = pick(page, quiet[F["ticker"]])                     # no note: just the date, as before
        assert f"(last traded {quiet[F['close_date']]})" in card
        assert not page.errors, page.errors
    finally:
        ctx.close()


def test_a_list_without_a_baseline_opens_on_the_example_and_asks_for_the_price(browser):
    plain = {k: v for k, v in DATA.items() if k != "baseline"}
    plain["fields"] = DATA["fields"][:5]
    plain["rows"] = [r[:5] for r in DATA["rows"]]
    ctx, page = open_app(browser, plain)
    try:
        assert "CLOSES" not in page.inner_text("#nyse-count")
        p = projection(page)
        assert p["tick"] == "EXM" and p["price"] == "50" and p["chart"]   # the example memo, as before
        card, price = pick(page, "JPM")
        assert "The SEC lists no prices: enter today's price" in card and price == ""
        page.wait_for_function(PROMPT)
        assert not projection(page)["template"]
        assert "$" not in page.inner_text("#nyse-list li:first-child small")
        assert not page.errors, page.errors
    finally:
        ctx.close()


def test_figures_typed_before_the_list_arrives_are_never_overwritten(browser):
    ctx, page = open_app(browser, hold=True)
    try:
        page.wait_for_function(CHART)                                 # the example memo, drawn; the list held back
        page.fill("#pj-price", "77")
        page.evaluate("() => window.releaseList()")
        page.wait_for_function("() => document.querySelectorAll('#nyse-list li').length > 0")
        page.wait_for_timeout(300)                                   # time for an opening choice to have happened
        p = projection(page)
        assert p["tick"] == "EXM" and p["price"] == "77" and not p["template"]
        assert page.locator("#picked").is_hidden()
        assert not page.errors, page.errors
    finally:
        ctx.close()
