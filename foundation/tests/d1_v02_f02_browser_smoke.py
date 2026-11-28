"""Supplementary automated usability/accessibility *smoke* check.

This is not a WCAG or assistive-technology certification, nor a Windows/Edge
or human novice evaluation. Chromium in GitHub Actions only.
"""
from __future__ import annotations
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

URL = os.environ.get("D1_F02_URL", "http://127.0.0.1:8514")
OUT = Path(os.environ["D1_F02_OUTPUT"])

def main():
    OUT.mkdir(parents=True, exist_ok=False)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for width, height, label in [(1440, 900, "desktop"), (780, 900, "narrow")]:
            page = browser.new_page(viewport={"width":width,"height":height})
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.goto(URL, wait_until="networkidle", timeout=120000)
            expect(page.get_by_text("D1 — guided material-system design")).to_be_visible()
            tabs = page.get_by_role("tab")
            assert tabs.count() == 4, f"Expected 4 tabs, got {tabs.count()}"
            labels = [tabs.nth(i).inner_text().strip() for i in range(4)]
            assert all(labels), labels
            # Keyboard operation of navigation, not merely a mouse screenshot.
            tabs.nth(1).focus()
            tabs.nth(1).press("Enter")
            expect(tabs.nth(1)).to_have_attribute("aria-selected", "true")
            assert page.get_by_text("WP3", exact=False).count() > 0
            tabs.nth(2).focus()
            tabs.nth(2).press("Enter")
            expect(tabs.nth(2)).to_have_attribute("aria-selected", "true")
            tabs.nth(3).focus()
            tabs.nth(3).press("Enter")
            expect(tabs.nth(3)).to_have_attribute("aria-selected", "true")
            tabs.nth(0).focus()
            tabs.nth(0).press("Enter")
            expect(tabs.nth(0)).to_have_attribute("aria-selected", "true")
            # Verify labelled controls on first tab: the key entry points.
            assert page.get_by_label("D1 workspace").count() == 1
            assert page.get_by_label("New D1 dossier filename").count() == 1
            assert page.get_by_role("button", name="Generate, evaluate and save dossier").count() == 1
            page.screenshot(path=str(OUT / (label + "-first-tab.png")), full_page=True)
            # Browser-based body text and horizontal overflow observations.
            measurements = page.evaluate("""() => ({
              screen: window.innerWidth,
              bodyScrollWidth: document.body.scrollWidth,
              documentScrollWidth: document.documentElement.scrollWidth,
              totalButtons: document.querySelectorAll('button').length,
              unlabeledButtons: Array.from(document.querySelectorAll('button')).filter(
                b => !((b.getAttribute('aria-label')||'').trim() ||
                       (b.textContent||'').trim() ||
                       (b.getAttribute('title')||'').trim())
              ).length,
              headings: Array.from(document.querySelectorAll('h1,h2,h3')).map(h=>h.textContent.trim())
            })""")
            if errors:
                raise AssertionError("Browser JS errors: " + repr(errors))
            results.append({"viewport":label, "tabs":labels, "keyboard_navigation":"passed",
                            "labelled_primary_controls":"passed", "measurements":measurements,
                            "js_errors":errors})
            page.close()
        browser.close()
    (OUT / "f02-browser-results.json").write_text(json.dumps(results,indent=2))
    print(json.dumps({"status":"PASS (automated Chromium smoke only)","results":results},indent=2))

if __name__ == "__main__":
    main()
