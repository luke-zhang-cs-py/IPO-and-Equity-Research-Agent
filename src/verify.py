"""Check a memo's KEY NUMBERS block: the maths, the scenario rules, sources, dates and flags.

    python src/verify.py memos/2026-10-06_101500.md      check one saved memo
    python src/verify.py memo.md --json                   the results as JSON
    python src/verify.py memo.md --report > report.md     a report to keep: the memo's figures and every check

With the memo's saved sources beside it (memos/X.sources.json, written by ipo_bot.py), the subject is also
checked against the SEC's own records: the ticker is one the SEC lists, the exchange is the one it lists the
ticker on, and any listing or delisting filing in the last year is flagged.

The block is the JSON the system prompt asks for at the end of every full assessment (ACCURACY CHECKS 11).
Every check prints PASS or FAIL with the numbers it compared. Exit code 1 if anything fails.
These checks are mechanical: a block can pass and the analysis still be wrong. They catch arithmetic that
doesn't add up, scenarios that contradict the rating, figures with no source or date, and outliers or
stale data nobody flagged.
"""
import datetime as dt
import json
import math
import pathlib
import re
import sys

import common

REL_TOL = 0.005          # 0.5%: rounding in a memo, not a different number
ABS_TOL = 1e-9           # float noise: two figures this close are the same number even when both are near zero
OVERWEIGHT, UNDERWEIGHT = 15.0, -10.0
BUY_BELOW_DIVISOR = 1 + OVERWEIGHT / 100   # 1.15: buy below PWV / 1.15, the highest price that still gives +15%
CONVICTION_OK = {"Medium", "High"}
RATINGS = {"Overweight", "Equal-weight", "Underweight", "NOT RATED"}


class BlockError(ValueError):
    pass


class _NotFinite(ValueError):
    pass


def _refuse(word):
    raise _NotFinite(f"{word} is not a number JSON allows")


def _finite(n):
    """n when it fits a float: NaN, Infinity and numbers too big for a float would crash the maths, not fail a check."""
    try:
        ok = math.isfinite(float(n))
    except OverflowError:
        ok = False
    if not ok:
        raise _NotFinite("a number too large to check")
    return n


def _loads(raw):
    return json.loads(raw, parse_constant=_refuse, parse_float=lambda s: _finite(float(s)),
                      parse_int=lambda s: _finite(int(s)))


def extract(memo):
    """The key_numbers object from the last ```json block in the memo."""
    blocks = re.findall(r"```json\s*(.*?)```", memo, re.S | re.I)
    bad = None
    for raw in reversed(blocks):           # an invalid block (an example, a stray snippet) does not hide a valid one
        try:
            data = _loads(raw)
        except json.JSONDecodeError as e:
            bad = bad or e
            continue
        except _NotFinite as e:            # NaN, Infinity, or a number no float can hold
            bad = bad or json.JSONDecodeError(str(e), raw, 0)
            continue
        except (RecursionError, ValueError):   # nested too deep to parse, or a number too long to read
            bad = bad or json.JSONDecodeError("nested too deep or too long to read", raw, 0)
            continue
        if isinstance(data, dict) and isinstance(data.get("key_numbers"), dict):
            return data["key_numbers"]
    if bad is not None:
        raise BlockError(f"the KEY NUMBERS block is not valid JSON (line {bad.lineno}: {bad.msg})")
    raise BlockError("no ```json block with a \"key_numbers\" object")


def close(a, b, rel=REL_TOL, abs_tol=ABS_TOL):
    return a is not None and b is not None and abs(a - b) <= max(rel * max(abs(a), abs(b)), abs_tol)


def _plain_number(x):
    """x when it is an int or float (not a bool), else None: a model-written field that may hold anything."""
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def _as_list(v):
    """A model-written list field as a list: a lone value becomes a list of one, nothing an empty list."""
    if isinstance(v, (list, tuple)):
        return list(v)
    return [] if v in (None, "", {}) else [v]


def _named(d, name):
    """d[name] for a name the model wrote, which may be a list or an object rather than a string."""
    return d.get(name) if isinstance(name, str) else None


def _input(k, name):
    inputs = k.get("inputs")
    v = inputs.get(name) if isinstance(inputs, dict) else None
    return _plain_number(v.get("value")) if isinstance(v, dict) else None


def _trading_days_between(a, b):
    """Weekdays after a, up to and including b (holidays not counted)."""
    if b <= a:
        return 0
    days = (b - a).days
    return sum((a + dt.timedelta(d)).weekday() < 5 for d in range(1, days + 1))


ISO_DAY = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")   # fromisoformat alone also takes "20261006" and "2026-W41-1"


def _date(s):
    """The date a model-written field starts with, written YYYY-MM-DD, else None."""
    text = str(s)
    if not ISO_DAY.match(text):
        return None
    try:
        return dt.date.fromisoformat(text[:10])
    except ValueError:
        return None


def _flagged(k, *words):
    text = " ".join(str(f) for f in _as_list(k.get("flags"))).lower()
    return all(w.lower() in text for w in words)


# ----------------------------------------------------------------------------- the checks

def market_cap(price, shares):
    return price * shares


def enterprise_value(mcap, debt, cash, preferred=0.0, minority=0.0):
    return mcap + debt + preferred + minority - cash


def pwv(scen):
    return sum(scen[c]["value"] * scen[c]["prob"] / 100 for c in ("bull", "base", "bear"))


def expected_rating(expected_return_pct, conviction):
    if expected_return_pct >= OVERWEIGHT and isinstance(conviction, str) and conviction in CONVICTION_OK:
        return "Overweight"
    if expected_return_pct <= UNDERWEIGHT:
        return "Underweight"
    return "Equal-weight"


def check(k):
    """[(name, passed, detail)] for every rule that applies to this block."""
    out = []

    def add(name, ok, detail=""):
        out.append((name, bool(ok), detail))

    inputs = k.get("inputs") or {}
    outputs = k.get("outputs") or {}
    # the block is written by a model: a wrong shape is a failed check, never a crash
    add("inputs is an object", isinstance(inputs, dict), type(inputs).__name__)
    add("outputs is an object", isinstance(outputs, dict), type(outputs).__name__)
    inputs = inputs if isinstance(inputs, dict) else {}
    outputs = outputs if isinstance(outputs, dict) else {}
    unknown = {str(u) for u in _as_list(k.get("unknown"))}
    sources = _as_list(k.get("sources"))
    as_of = _date(k.get("as_of"))
    add("as_of date present", as_of is not None, str(k.get("as_of")))
    subj = k.get("subject") or {}
    add("subject is an object", isinstance(subj, dict), type(subj).__name__)
    subj = subj if isinstance(subj, dict) else {}
    add("identity: company, ticker, exchange and share class given",
        all(str(subj.get(f) or "").strip() for f in ("company", "ticker", "exchange", "share_class")),
        json.dumps(subj))

    # A9, A3, A10: every input is sourced and dated, or null and named as unknown
    for name, v in inputs.items():
        if not isinstance(v, dict):
            add(f"input {name} is an object", False, repr(v))
            continue
        val = v.get("value")
        if val is None:
            add(f"{name}: missing value is listed in unknown", name in unknown)
            continue
        add(f"{name}: value is a plain number", _plain_number(val) is not None, repr(val))
        add(f"{name}: has a source", bool(str(v.get("source") or "").strip()))
        add(f"{name}: has an as-of date", _date(v.get("as_of")) is not None, str(v.get("as_of")))
    add("sources are listed", bool(sources), f"{len(sources)} sources")

    # A3: a price more than one trading day old must be flagged stale
    p = inputs.get("price") if isinstance(inputs.get("price"), dict) else None
    if p and _date(p.get("as_of")) and as_of and (p.get("basis") or "last close") != "offer midpoint":
        lag = _trading_days_between(_date(p["as_of"]), as_of)
        if lag > 1:
            add("stale price is flagged", _flagged(k, "stale"), f"price is {lag} trading days old")

    # A4: reconcile
    price, shares = _input(k, "price"), _input(k, "diluted_shares")
    mc = _plain_number(outputs.get("market_cap"))
    if price is not None and shares is not None:
        want = market_cap(price, shares)
        add("market cap = price x fully diluted shares", close(mc, want), f"block {mc}, recomputed {want:,.0f}")
    elif mc is not None:
        add("market cap has both inputs", False, "price or diluted_shares is missing but market_cap is given")
    ev = _plain_number(outputs.get("enterprise_value"))
    debt, cash = _input(k, "debt"), _input(k, "cash")
    if mc is not None and debt is not None and cash is not None:
        want = enterprise_value(mc, debt, cash, _input(k, "preferred") or 0.0, _input(k, "minority_interest") or 0.0)
        add("EV = market cap + debt + preferred + minority interest - cash", close(ev, want),
            f"block {ev}, recomputed {want:,.0f}")
    elif ev is not None:
        add("EV has its inputs", False, "market_cap, debt or cash is missing but enterprise_value is given")
    values = {**{n: _input(k, n) for n in inputs}, "market_cap": mc, "enterprise_value": ev}
    listed = _as_list(outputs.get("multiples"))
    multiples = [m for m in listed if isinstance(m, dict)]
    add("every multiple is an object", len(multiples) == len(listed), "")
    for m in multiples:
        num, den, val = _named(values, m.get("numerator")), _named(values, m.get("denominator")), _plain_number(m.get("value"))
        if num is None or den in (None, 0):
            add(f"multiple {m.get('name')}: inputs present", False, f"{m.get('numerator')} / {m.get('denominator')}")
        else:
            add(f"multiple {m.get('name')} recomputes", close(val, num / den, rel=0.01),
                f"block {val}, recomputed {num / den:.4g}")
    for seg in [s for s in _as_list(k.get("segments")) if isinstance(s, dict)]:
        total = _named(values, seg.get("total"))
        parts = [_plain_number(x.get("value")) if isinstance(x, dict) else None for x in _as_list(seg.get("parts"))]
        if total is not None and parts and None not in parts:
            add(f"segments add up to {seg.get('total')}", close(sum(parts), total, rel=0.01),
                f"parts {sum(parts):,.0f}, total {total:,.0f}")

    # A5: one period per multiple
    for m in multiples:
        periods = {str(_named(inputs, x).get("period") or "") for x in (m.get("numerator"), m.get("denominator"))
                   if isinstance(_named(inputs, x), dict)}
        named = str(m.get("name") or "")                 # "EV/Revenue LTM" promises LTM inputs
        kinds = {w for per in periods | {named} for w in ("LTM", "NTM", "FY") if re.search(rf"\b{w}", per.upper())}
        add(f"multiple {m.get('name')}: one kind of period", len(kinds) <= 1,
            ", ".join(sorted(p for p in periods if p)) or "n/a")

    # A6: outliers must be flagged
    rev, rev0 = _input(k, "revenue"), _input(k, "revenue_prior")
    if ev is not None and rev:
        if ev / rev > 50:
            add("EV/revenue above 50x is flagged", _flagged(k, "outlier"), f"{ev / rev:.1f}x")
    if rev and rev0 and rev0 > 0 and rev / rev0 - 1 > 3:
        add("revenue growth above 300% is flagged", _flagged(k, "outlier"), f"{100 * (rev / rev0 - 1):.0f}%")
    for name in ("net_income", "operating_income", "gross_profit"):
        x = _input(k, name)
        if x is not None and rev:
            margin = x / rev
            if not -1 <= margin <= 1:
                add(f"{name} margin outside -100%..100% is flagged", _flagged(k, "outlier"), f"{100 * margin:.0f}%")

    # A8: scenarios
    scen = k.get("scenarios")
    rating = k.get("rating")
    add("rating is one of the four", isinstance(rating, str) and rating in RATINGS, str(rating))
    if rating == "NOT RATED":
        add("NOT RATED has no scenarios", not scen)
    elif isinstance(scen, dict):
        try:
            vals = {c: float(scen[c]["value"]) for c in ("bull", "base", "bear")}
            probs = {c: float(scen[c]["prob"]) for c in ("bull", "base", "bear")}
        except (KeyError, TypeError, ValueError):
            add("scenarios have bull, base and bear values and probabilities", False, json.dumps(scen)[:200])
        else:
            add("probabilities add up to 100%", abs(sum(probs.values()) - 100) < 0.01, f"{sum(probs.values())}")
            add("probabilities in 5% steps", all(abs(p / 5 - round(p / 5)) < ABS_TOL for p in probs.values()),
                str(list(probs.values())))
            add("bear < base < bull", vals["bear"] < vals["base"] < vals["bull"],
                f"{vals['bear']} / {vals['base']} / {vals['bull']}")
            want = sum(vals[c] * probs[c] / 100 for c in vals)   # from the checked numbers, not the raw text
            add("PWV matches the probabilities and values", close(_plain_number(scen.get("pwv")), want),
                f"block {scen.get('pwv')}, recomputed {want:.4g}")
            ref = _plain_number(scen.get("reference_price"))
            er = _plain_number(scen.get("expected_return_pct"))
            if ref:
                want_er = 100 * (want / ref - 1)
                add("expected return = PWV / reference price - 1", er is not None and abs(er - want_er) < 0.5,
                    f"block {er}, recomputed {want_er:.2f}%")
                for c, v in vals.items():
                    if v > 5 * ref or v < ref / 5:
                        add(f"{c} value beyond 5x / one-fifth of the price is flagged", _flagged(k, "outlier"),
                            f"{v} vs {ref}")
            if er is not None:
                want_r = expected_rating(er, k.get("conviction"))
                add("rating follows the thresholds", rating == want_r,
                    f"expected return {er}%, conviction {k.get('conviction')} -> {want_r}; block says {rating}")
                add("no positive rating with an expected loss", not (er < 0 and rating == "Overweight"))
            ipo = k.get("ipo_ratings")
            if isinstance(ipo, dict):
                add("Participate only with an Overweight rating",
                    (ipo.get("at_offer") == "Participate") == (rating == "Overweight"), json.dumps(ipo))
                bb = _plain_number(ipo.get("buy_below"))
                if ipo.get("aftermarket") == "Buy below":
                    add(f"buy-below = PWV / {BUY_BELOW_DIVISOR:g}", close(bb, want / BUY_BELOW_DIVISOR, rel=0.01),
                        f"block {bb}, recomputed {want / BUY_BELOW_DIVISOR:.4g}")
            stop = _plain_number(k.get("stop_working_price"))
            add("a rating comes with a stop-working price", stop is not None, str(k.get("stop_working_price")))
            if stop is not None and ref:
                add("stop-working price below the reference price", stop < ref, f"{stop} vs {ref}")
    else:
        add("a rated stock has scenarios", False, "scenarios missing")
    return out


def check_memo(memo):
    try:
        k = extract(memo)
    except BlockError as e:
        return [("KEY NUMBERS block present and valid", False, str(e))]
    return [("KEY NUMBERS block present and valid", True, "")] + check(k)


# ----------------------------------------------------------------------------- identity against the SEC's records
#
# check() can only see the memo, so it checks that an identity is *given*. With the tool results the memo was
# written from, these checks confirm that it is *right*: the ticker is one the SEC lists for the company, the
# exchange is the one the SEC lists it on, and any listing or delisting filing in the last year is flagged.

SEC_IDENTITY_TOOLS = ("edgar_lookup", "edgar_listing", "edgar_filings")
EXCHANGE_NAMES = {"NEW YORK STOCK EXCHANGE": "NYSE", "NYSE MKT": "NYSE AMERICAN", "AMEX": "NYSE AMERICAN",
                  "NASDAQ GLOBAL SELECT": "NASDAQ", "NASDAQ GLOBAL MARKET": "NASDAQ", "NASDAQ CAPITAL MARKET": "NASDAQ",
                  "THE NASDAQ STOCK MARKET": "NASDAQ", "CBOE BZX": "CBOE", "BATS": "CBOE"}


def _exchange(name):
    """One spelling per exchange: 'New York Stock Exchange' and 'NYSE' are the same listing."""
    n = re.sub(r"\s+", " ", str(name or "").upper()).strip()
    return EXCHANGE_NAMES.get(n, n)


def _ticker(t):
    """BRK.B, BRK-B and BRK/B are one share class written three ways."""
    return re.sub(r"[.\-/ ]", "", str(t or "").upper())


def _sec_results(sources, tools):
    """(tool, data) for every readable, successful result from these tools. A result cut short when it was
    saved is not readable JSON and is skipped, never guessed at."""
    for s in sources or []:
        if not isinstance(s, dict) or s.get("tool") not in tools or s.get("error"):
            continue
        try:
            data = json.loads(s.get("result") or "")
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict):
            yield s["tool"], data.get("data")


def _sec_records(sources):
    """[(tickers, exchanges)], one per company record among the sources."""
    records = []
    for tool, data in _sec_results(sources, SEC_IDENTITY_TOOLS):
        if tool == "edgar_lookup" and isinstance(data, list):
            records += [([r.get("ticker")], [r.get("exchange")]) for r in data if isinstance(r, dict)]
        elif isinstance(data, dict):
            records.append((data.get("tickers") or [], data.get("exchanges") or []))
    return records


def check_identity(k, sources):
    """[(name, passed, detail)]: the memo's subject against the SEC records among its sources."""
    subj = k.get("subject") if isinstance(k.get("subject"), dict) else {}
    ticker, exchange = _ticker(subj.get("ticker")), _exchange(subj.get("exchange"))
    records = _sec_records(sources)
    if not records:
        return [("identity checked against an SEC record", False,
                 "no edgar_lookup, edgar_listing or edgar_filings result among the sources")]
    out = []
    mine = [(ts, exs) for ts, exs in records if ticker and ticker in {_ticker(t) for t in ts}]
    if not mine and subj.get("type") == "ipo":
        out.append(("identity: ticker is one the SEC lists", True,
                    "an IPO's ticker is not in the SEC's lists until it trades"))
    else:
        out.append(("identity: ticker is one the SEC lists", bool(mine),
                    f"memo {subj.get('ticker')!r}; SEC {sorted({str(t) for ts, _ in records for t in ts if t})}"))
    if mine:
        listed = {_exchange(e) for _, exs in mine for e in exs if e}
        out.append(("identity: exchange is the one the SEC lists", exchange in listed,
                    f"memo {subj.get('exchange')!r}; SEC {sorted(listed)}"))
    events = [e for _, data in _sec_results(sources, ("edgar_listing",)) if isinstance(data, dict)
              for e in data.get("listing_events") or [] if isinstance(e, dict)]
    if events:
        flags = " ".join(str(f) for f in _as_list(k.get("flags"))).lower()
        out.append(("listing or delisting filings in the last year are flagged", "listing" in flags,
                    ", ".join(f"{e.get('form')} filed {e.get('filed')}" for e in events)))
    return out


def check_memo_with_sources(memo, sources):
    """check_memo, plus the identity checks when the memo has a block and its sources are known."""
    rows = check_memo(memo)
    if rows[0][1] and sources is not None:
        rows += check_identity(extract(memo), sources)
    return rows


# ----------------------------------------------------------------------------- the report
#
# What the checks found, as a document to keep or pass on: who the memo is about, its rating and scenarios, the figures
# it used, every check (failures first, with what they compared), its flags, unknowns and sources. Every value is
# printed as str() prints it, so the browser demo (ipo-core.js, memoReport) writes the same text, and a test holds the
# two to it.

def _get(o, key):
    return o.get(key) if isinstance(o, dict) else None


def _cell(v):
    """A value as Markdown text: str(v), nothing for a missing or empty one, and no | or line break to split a table."""
    if v is None or (isinstance(v, str) and v == ""):
        return ""
    return str(v).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def _row(cells):
    return "| " + " | ".join(cells) + " |"


def report(memo, results, checked_on):
    """A Markdown report of one memo: results are check_memo's (or check_memo_with_sources') rows, checked_on the date
    the checks ran. A memo with no readable block still gets one: its title, its verdict and the failed check."""
    try:
        k = extract(memo)
    except BlockError:
        k = None
    subj = _get(k, "subject")
    ids = [x for x in (_cell(_get(subj, "ticker")), _cell(_get(subj, "exchange"))) if x]
    out = ["# Memo check: " + (_cell(_get(subj, "company")) or "untitled memo") + (" (" + ", ".join(ids) + ")" if ids else ""), ""]
    as_of = _cell(_get(k, "as_of"))
    out += ["Checked " + checked_on + (" · KEY NUMBERS as of " + as_of if as_of else "") + ".", ""]
    bad = [r for r in results if not r[1]]
    out += [(f"**{len(bad)} of {len(results)} checks fail.**" if bad else f"**All {len(results)} checks pass.**"), ""]
    if k is not None:
        rating, conviction, stop = (_cell(k.get(f)) for f in ("rating", "conviction", "stop_working_price"))
        said = [p for p in (rating, conviction and conviction + " conviction", stop and "stop-working price " + stop) if p]
        if said:
            out += ["## Rating", "", ", ".join(said) + ".", ""]
        sc = k.get("scenarios")
        if isinstance(sc, dict):
            out += ["## Scenarios", "", _row(["Case", "Value", "Probability (%)"]), _row(["---"] * 3)]
            out += [_row([case.capitalize(), _cell(_get(sc.get(case), "value")), _cell(_get(sc.get(case), "prob"))])
                    for case in ("bull", "base", "bear")]
            out.append("")
            sums = [f"- {label}: {_cell(sc.get(key))}" for label, key in (
                ("Reference price", "reference_price"), ("Probability-weighted value", "pwv"),
                ("Expected return (%)", "expected_return_pct")) if _cell(sc.get(key))]
            if sums:
                out += sums + [""]
        inputs = k.get("inputs")
        if isinstance(inputs, dict) and inputs:
            out += ["## Inputs", "", _row(["Input", "Value", "Unit", "As of", "Source"]), _row(["---"] * 5)]
            for key, v in inputs.items():
                fields = [_cell(_get(v, f)) for f in ("value", "unit", "as_of", "source")] if isinstance(v, dict) \
                    else [_cell(v), "", "", ""]
                out.append(_row([_cell(key)] + fields))
            out.append("")
        outputs = k.get("outputs")
        if isinstance(outputs, dict) and outputs:
            out += ["## Outputs", "", _row(["Output", "Value"]), _row(["---"] * 2)]
            for key, v in outputs.items():
                if key == "multiples" and isinstance(v, list):
                    out += [_row([_cell(_get(m, "name")) or "multiple", _cell(m.get("value")) if isinstance(m, dict)
                                  else _cell(m)]) for m in v]
                else:
                    out.append(_row([_cell(key), _cell(v)]))
            out.append("")
    out += ["## Checks", ""]
    for name, ok, detail in bad + [r for r in results if r[1]]:
        out.append(("- PASS " if ok else "- FAIL ") + name + (": " + detail if detail and not ok else ""))
    out.append("")
    if k is not None:
        for title, key in (("Flags", "flags"), ("Unknowns", "unknown")):
            items = [str(u) for u in _as_list(k.get(key))]
            if items:
                out += ["## " + title, ""] + ["- " + i for i in items] + [""]
        sources = _as_list(k.get("sources"))
        if sources:
            out += ["## Sources", ""]
            for src in sources:
                if isinstance(src, dict):
                    head = _cell(src.get("id"))
                    text = ", ".join(x for x in (_cell(src.get(f)) for f in ("title", "url", "date")) if x)
                    out.append("- " + ("[" + head + "] " if head else "") + text)
                else:
                    out.append("- " + _cell(src))
            out.append("")
    out.append("_The checks are mechanical: a memo can pass them all and its analysis still be wrong._")
    return "\n".join(out) + "\n"


def _sources_beside(path):
    """The tool results ipo_bot.save wrote next to a memo (memos/X.md -> memos/X.sources.json), or None."""
    p = pathlib.Path(path)
    beside = p.with_name(p.stem + ".sources.json")
    return json.loads(beside.read_text(encoding="utf-8")) if beside.exists() else None


def main(argv):
    common.utf8_console()
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        sys.exit(__doc__)
    bad = 0
    for path in paths:
        with open(path, encoding="utf-8") as f:
            memo = f.read()
        results = check_memo_with_sources(memo, _sources_beside(path))
        bad += sum(not ok for _, ok, _ in results)
        if "--report" in argv:
            print(report(memo, results, dt.date.today().isoformat()), end="")
        elif "--json" in argv:
            print(json.dumps([{"check": n, "pass": ok, "detail": d} for n, ok, d in results], indent=1))
        else:
            print(f"\n{path}")
            for n, ok, d in results:
                print(f"  {'PASS' if ok else 'FAIL'}  {n}" + (f"  ({d})" if d and not ok else ""))
            print(f"  {sum(ok for _, ok, _ in results)} of {len(results)} checks pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
