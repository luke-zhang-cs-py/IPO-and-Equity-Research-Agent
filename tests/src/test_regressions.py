"""Regression tests for the code-scan fixes in src/: each failed before its fix. Offline."""
import json
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "src"))

import audit  # noqa: E402
import execution  # noqa: E402
import monitor  # noqa: E402
import paper  # noqa: E402
import portfolio  # noqa: E402
import tools  # noqa: E402
import track  # noqa: E402
import verify  # noqa: E402

EXAMPLE = json.loads((pathlib.Path(__file__).resolve().parents[2] / "portfolio.example.json").read_text(encoding="utf-8"))


def view(**extra):
    return portfolio.valued(portfolio.validate({**EXAMPLE, **extra}))


def test_a_fill_at_the_limit_stays_inside_the_risk_budget():
    # entry 100, stop 99: a fill at the 0.5% limit (100.45) costs 1.45 a share at the stop, not 1.00
    signal = {"symbol": "RRR", "entry": 100.0, "stop": 99.0, "conviction": "High", "sector": "Energy"}
    broker = execution.SimBroker({"RRR": {"bid": 100.43, "ask": 100.45, "depth": 10_000_000}}, impact=0.0)
    out = execution.execute_buy(view(), signal, broker)
    assert out["filled"] > 0 and out["loss_at_stop"] <= out["risk_budget"] + 1e-6, out
    assert out["planned"] <= out["sized_at_entry"]


def test_guardrail_state_survives_a_fill():
    v = view(equity_high=1_000_000.0)
    after = execution.after_fill(v, "XYZ", 10, 50.0, "Energy", fee=1.5)
    assert after["equity_high"] == 1_000_000.0 and after["halted"] is False
    assert after["cash"] == pytest.approx(v["cash"] - 501.5)
    halted = execution.after_fill(view(halted=True), "XYZ", 1, 50.0, "Energy")
    assert halted["halted"] is True


def test_no_attempts_is_not_an_index_error():
    signal = {"symbol": "DDD", "entry": 50.0, "stop": 45.0, "conviction": "Medium", "sector": "Energy"}
    out = execution.execute_buy(view(), signal, execution.SimBroker({"DDD": {"bid": 49.98, "ask": 50.0, "depth": 10**6}}),
                                attempts=0)
    assert out["status"] == "not submitted" and out["filled"] == 0


@pytest.mark.parametrize("expr", ["exp(1000)", "1e10**100", "((10**100)**100)**100"])
def test_the_calculator_reports_huge_results_instead_of_crashing(expr):
    text, is_error = tools.run_tool("calculate", {"expression": expr})
    assert is_error and "too large" in text


def test_a_read_that_times_out_is_a_tool_error(monkeypatch):
    class Slow:
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            raise TimeoutError("timed out")

    monkeypatch.setattr(tools.urllib.request, "urlopen", lambda *a, **k: Slow())
    with pytest.raises(tools.ToolError, match="failed mid-response"):
        tools._get("https://example.test/x")


def test_the_ledger_folder_is_created_with_its_parents(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "LEDGER", tmp_path / "runs" / "stamp" / "ledger.jsonl")
    tools.record_forecast("ABC", "Overweight", 20.0, 10.0, "2026-01-02", 12, 14.0, 11.0, 8.0, 25, 50, 25)
    assert (tmp_path / "runs" / "stamp" / "ledger.jsonl").exists()


def memo(block):
    return "A memo.\n```json\n" + json.dumps({"key_numbers": block}) + "\n```\n"


def test_verify_fails_bad_shapes_instead_of_crashing():
    for block in ({"inputs": ["a"]}, {"outputs": {"multiples": ["P/E"]}}, {"segments": ["x", {"parts": ["y"]}]}):
        rows = verify.check(verify.extract(memo(block)))
        assert any(not ok for _, ok, _ in rows), block


def test_pwv_uses_the_checked_numbers():
    scen = {"bull": {"value": "130", "prob": 25}, "base": {"value": 110, "prob": 50}, "bear": {"value": "80", "prob": "25"},
            "pwv": 107.5}
    rows = {name: ok for name, ok, _ in verify.check({"rating": "Overweight", "scenarios": scen})}
    assert rows["PWV matches the probabilities and values"] is True


def test_an_invalid_snippet_does_not_hide_the_real_block():
    text = memo({"rating": "Hold"}) + "\nExample:\n```json\n{not json\n```\n"
    assert verify.extract(text) == {"rating": "Hold"}
    with pytest.raises(verify.BlockError, match="not valid JSON"):
        verify.extract("```json\n{oops\n```")


def test_sizing_a_held_symbol_with_no_price_is_refused():
    raw = {**EXAMPLE, "holdings": [*EXAMPLE["holdings"], {"symbol": "NOPR", "shares": 1000, "cost_basis": 10.0}]}
    v = portfolio.valued(portfolio.validate(raw))
    assert "NOPR" in v["unpriced"]
    with pytest.raises(portfolio.PortfolioError, match="no price"):
        portfolio.size_position(v, "NOPR", 10.0, 9.0, "Medium")


@pytest.mark.parametrize("base", ["https://evil.example/paper-api", "http://paper-api.alpaca.markets",
                                  "https://paper-api.alpaca.markets.evil.example"])
def test_alpaca_keys_go_only_to_the_paper_host(base):
    with pytest.raises(execution.BrokerError):
        paper.AlpacaPaper("k", "s", base=base, http=lambda *a: {})
    assert paper.AlpacaPaper("k", "s", http=lambda *a: {}).base == paper.ALPACA_PAPER


def test_an_unreadable_quote_time_is_stale_data():
    m = monitor.Monitor()
    reason = m.gate({"quote": {"time": "yesterday-ish", "bid": 10, "ask": 10.01, "last": 10}}, now="2026-01-02T15:00:00Z")
    assert reason and reason.startswith("stale data")


def test_an_unreadable_audit_reply_is_a_fail_verdict():
    out = audit.parse("{cut off mid", [("PWV", True, "")])
    assert out["verdict"] == "fail" and out["mechanical"][0]["pass"] is True


def test_one_unpriceable_ticker_leaves_its_row_pending(monkeypatch):
    import urllib.error

    def gone(symbol, start, end):
        raise urllib.error.HTTPError("u", 404, "Not Found", None, None)

    monkeypatch.setattr(track, "closes", gone)
    import datetime as dt
    assert track.close_on("GONE", dt.date(2025, 1, 2)) is None


@pytest.mark.parametrize("raw", ["[" * 30000 + "]" * 30000, '{"key_numbers": {"x": ' + "9" * 5000 + "}}"],
                         ids=["deep", "huge-number"])
def test_a_block_nested_too_deep_or_with_a_huge_number_is_a_block_error_not_a_crash(raw):
    with pytest.raises(verify.BlockError, match="not valid JSON"):
        verify.extract(f"memo\n```json\n{raw}\n```")


@pytest.mark.parametrize("bad", ["NaN", "Infinity", "-Infinity", "1e400", "9" * 400])
def test_a_number_the_maths_cannot_take_fails_the_block_not_the_checker(bad):
    memo = '```json\n{"key_numbers": {"rating": "NOT RATED", "scenarios": {"bull": {"prob": %s}}}}\n```' % bad
    (name, ok, detail), = verify.check_memo(memo)
    assert not ok and "not valid JSON" in detail


# ----------------------------------------------------------------------------- the 2026-12 maintenance pass

@pytest.mark.parametrize("expr", ["1e308 * 10", "1e400 - 1e400", "-1e400"])
def test_the_calculator_never_answers_infinity_or_nan(expr):
    # json.dumps wrote these as Infinity and NaN: not JSON, and no figure a memo can use
    text, is_error = tools.run_tool("calculate", {"expression": expr})
    assert is_error and "not a finite number" in text, text


@pytest.mark.parametrize("expr", ["abs((-4) ** 0.5)", "(-8) ** (1 / 3)"])
def test_the_calculator_gives_no_real_answer_to_a_negative_number_to_a_fractional_power(expr):
    # Python's ** answers these with a complex number: abs() turned (-4) ** 0.5 into 2.0, and the other was a JSON
    # serialization error instead of the reason
    text, is_error = tools.run_tool("calculate", {"expression": expr})
    assert is_error and "no real result" in text, text


def test_the_calculator_still_raises_negative_numbers_to_whole_powers():
    for expr, want in (("(-8) ** 2", 64), ("(-2.0) ** -1", -0.5), ("(-8) ** 3.0", -512.0), ("2 ** 0.5", 2 ** 0.5)):
        text, is_error = tools.run_tool("calculate", {"expression": expr})
        assert not is_error and json.loads(text)["result"] == want, text


def test_later_signals_in_a_run_see_the_cash_the_fees_took(tmp_path):
    # The broker charges 1%: the first buy (100 AAA at 50, the order-value cap) costs 5,000 and 50 in fees, leaving
    # 4,950, so the second signal's cash limit is 495 BBB at 10. Sized on 5,000, it bought 500 and overdrew the account.
    pf = {"cash": 10_000, "rules": {"max_position_pct": 100, "max_sector_pct": 100, "risk_per_trade_pct": 100,
                                    "min_cash_pct": 0, "max_order_value": 5_000}}
    broker = execution.SimBroker({"AAA": {"bid": 49.99, "ask": 50.0, "depth": 10**6},
                                  "BBB": {"bid": 9.99, "ask": 10.0, "depth": 10**6}}, impact=0.0, fee_rate=0.01)
    signals = [{"symbol": "AAA", "entry": 50.0, "stop": 40.0}, {"symbol": "BBB", "entry": 10.0, "stop": 8.0}]
    start = portfolio.valued(portfolio.validate(pf))
    first, second = (ln["result"] for ln in paper.run(signals, start, broker, log=tmp_path / "log.jsonl"))
    assert first["filled"] == 100 and first["fees"] == pytest.approx(50.0)
    assert second["sized_at_entry"] == 495 and second["filled"] == 495


@pytest.mark.parametrize("months", [0, -3, 10**6, True, "twelve"])
def test_a_forecast_needs_a_horizon_it_can_mature_in(months, tmp_path, monkeypatch):
    # 0 or a negative horizon was due before the forecast was made; 10**6 months lands past the year 9999, and that
    # one row crashed track.py's report for the whole ledger
    monkeypatch.setattr(tools, "LEDGER", tmp_path / "ledger.jsonl")
    with pytest.raises(tools.ToolError, match="horizon_months"):
        tools.record_forecast("ABC", "Overweight", 20.0, 10.0, "2026-01-02", months)
    assert not (tmp_path / "ledger.jsonl").exists()


def test_a_forecast_horizon_of_a_month_to_ten_years_is_logged(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "LEDGER", tmp_path / "ledger.jsonl")
    for months in (1, 120, "12"):
        tools.record_forecast("ABC", "Overweight", 20.0, 10.0, "2026-01-02", months)
    rows = (tmp_path / "ledger.jsonl").read_text(encoding="utf-8").splitlines()
    assert [json.loads(r)["horizon_months"] for r in rows] == [1, 120, 12]


@pytest.mark.parametrize("raw, refusal", [
    ({"rules": [1]}, "rules must be an object"), ({"rules": "strict"}, "rules must be an object"),
    ({"rules": {"conviction_scale": [0.5, 1]}}, "rules.conviction_scale must be an object"),
    ({"holdings": {"symbol": "AAA"}}, "holdings must be a list"), ({"holdings": "AAA"}, "holdings must be a list"),
    ({"holdings": 5}, "holdings must be a list")])
def test_a_portfolio_file_of_the_wrong_shape_is_refused_not_a_traceback(raw, refusal):
    # these raised TypeError or AttributeError (a traceback from ipo_bot.py --portfolio), or read "AAA" as three holdings
    with pytest.raises(portfolio.PortfolioError, match=refusal):
        portfolio.validate({**EXAMPLE, **raw})
