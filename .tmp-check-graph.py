# -*- coding: utf-8 -*-
"""Verify the graph viewer renders: console errors + screenshot."""
import sys
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto("http://127.0.0.1:8000/agentic-programming/sims/graph-viewer/main.html",
              wait_until="load", timeout=30000)
    # wait for vis-network canvas + stabilization
    page.wait_for_selector("canvas", timeout=15000)
    page.wait_for_timeout(6000)
    page.screenshot(path=".tmp-graph-viewer.png")
    # quick stats: legend groups count
    body = page.inner_text("body")
    print("console_errors:", len(errs))
    for e in errs[:3]:
        print("  ERR:", e[:160])
    for kw in ["FUND", "PROMPT", "MULTI", "CAP"]:
        print("legend has", kw, ":", kw in body)
    browser.close()
