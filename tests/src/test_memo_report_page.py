"""The demo's "03 Check a memo" tab writes a report (docs/app/index.html, memoReport in ipo-core.js), in a browser.

The report follows the block as it is edited, puts failures first, and downloads as memo-check-<ticker>-<date>.md with
exactly the text shown. Needs Playwright's Chromium and skips without it (the browser fixture); pages are served
through Playwright's routing, as in test_nyse_page.py, so nothing leaves the machine.
"""
import re

from test_nyse_page import browser, open_app  # noqa: F401  (browser is the shared fixture)


def report(page):
    return page.evaluate("() => document.getElementById('report').textContent")      # exactly, trailing newline and all


def test_the_memo_tab_writes_a_report_that_follows_the_block_and_downloads(browser, tmp_path):  # noqa: F811
    ctx, page = open_app(browser)
    try:
        page.click("#t-check")
        text = report(page)
        today = page.evaluate("() => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1)"
                              ".padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }")
        assert text.startswith("# Memo check: Example Corp (EXM, NYSE)") and f"Checked {today}" in text
        total = int(re.search(r"(\d+) CHECKS PASS", page.inner_text("#score")).group(1))
        assert f"**All {total} checks pass.**" in text and "| Bull | 80 | 30 |" in text and "## Sources" in text

        page.click("[data-load=rating]")                          # a gloomier bear case: the rating no longer fits
        text = report(page)
        assert "checks fail.**" in text and "- FAIL rating follows the thresholds" in text
        assert text.index("- FAIL ") < text.index("- PASS ")        # failures first
        assert "| Bear | 35 | 35 |" in text

        page.fill("#memo", "no block here")                         # typing updates it too
        assert report(page).startswith("# Memo check: untitled memo") and "**1 of 1 checks fail.**" in report(page)

        page.click("[data-load=good]")
        with page.expect_download() as got:
            page.click("#report-dl")
        saved = tmp_path / "report.md"
        got.value.save_as(saved)
        assert got.value.suggested_filename == f"memo-check-EXM-{today}.md"
        assert saved.read_bytes().decode("utf-8") == report(page)    # the file is the text shown, byte for byte
        assert page.inner_text("#report-msg") == f"Saved memo-check-EXM-{today}.md"
        page.fill("#memo", "no block here")                         # no ticker: the file is named for the memo
        with page.expect_download() as got:
            page.click("#report-dl")
        assert got.value.suggested_filename == f"memo-check-memo-{today}.md"

        page.click("#report-copy")                                  # headless: the clipboard may refuse, never throw
        page.wait_for_function("() => document.getElementById('report-msg').textContent !== ''")
        assert page.inner_text("#report-msg") in ("Copied", "Copy is blocked here: select the report and copy it")
        assert not page.errors, page.errors
    finally:
        ctx.close()
