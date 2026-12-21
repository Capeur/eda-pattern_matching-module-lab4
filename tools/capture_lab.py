#!/usr/bin/env python3
"""Screenshot of the built lab for the landing page: site_src/img/lab-<lang>.png (en, fr, zh).

    /home/capeur/eda-venv/bin/python /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090   # in another shell, from this repo's root
    /home/capeur/eda-venv/bin/python tools/capture_lab.py [--base http://127.0.0.1:8090]                     # then rebuild the site

Shows the chip with its five shapes on three layers, the measurer line (shape D measured: thin 1 < limit 3) and
the challenge panel — the canvas + metrics block of the lab.
"""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://127.0.0.1:8090")
args = ap.parse_args()

with sync_playwright() as p:
    b = p.chromium.launch()
    for lang, prefix in (("en", ""), ("fr", "fr/"), ("zh", "zh/")):
        pg = b.new_page(viewport={"width": 1280, "height": 1100}, device_scale_factor=1)
        pg.goto(f"{args.base.rstrip('/')}/{prefix}tools/single-layer-region/index.html", wait_until="networkidle")
        pg.add_style_tag(content="html{scroll-behavior:auto!important}")
        pg.wait_for_selector("#lab-root canvas")
        # measure shape D with its own button (a real learner action: the measurer line fills in)
        pg.locator(".lab-extra-actions button", has_text="D").first.click()
        pg.wait_for_timeout(500)
        pg.wait_for_timeout(800)   # the shared chrome redraws the workspace when its size settles
        out = HERE / "site_src/img" / f"lab-{lang}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        pg.locator(".tool-layout").screenshot(path=str(out))
        print("wrote", out)
        pg.close()
    b.close()
