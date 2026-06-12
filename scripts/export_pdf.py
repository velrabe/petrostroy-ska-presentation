#!/usr/bin/env python3
"""Экспорт HTML-презентации в PDF 1920×1080."""

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "index.html"
OUTPUT = ROOT / "Презентация Петрострой СКА.pdf"


def export_pdf() -> None:
    url = HTML.as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        page.goto(url, wait_until="networkidle")
        page.pdf(
            path=str(OUTPUT),
            width="1920px",
            height="1080px",
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            prefer_css_page_size=True,
        )
        browser.close()
    print(f"PDF сохранён: {OUTPUT}")


if __name__ == "__main__":
    export_pdf()
