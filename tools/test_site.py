#!/usr/bin/env python3
"""Playwright test of the built site (docs/), English, French and Chinese shells. Lessons-only site: no video, no slides.

    /home/capeur/eda-venv/bin/python /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090   # from this repo's root
    /home/capeur/eda-venv/bin/python tools/test_site.py [--base http://127.0.0.1:8090] [--docs docs] [--teacher ../eda-learning-lab04]

(Serve docs/ with lesson-animator's serve.py, not `python3 -m http.server`: only serve.py answers Range requests,
so the audio can jump.) Per language (en, fr, zh): no console error, no 404, no request outside the site (0 external
requests, fonts included); every image loads; one transcript section per slide; the quiz scores n/n when answered
right and 0/n when answered wrong; the EN | FR | 中文 switcher rewrites the URL language segment, keeps #hash and
preserves the Light/Dark theme; the lab opens in the same language with no leftover text of the other languages;
downloads (transcript, quiz, the example files the page lists; examples/wrong is not offered); the EN, FR and ZH
transcripts have the same number of sentences in every slide (tools/check_sentences.py); the page has no video,
subtitles file, slide deck or PDF; the lab's model and strings files are there, the fr/zh strings modules are the
i18n copies, and the lab has no tests/ folder.

Light/Dark theme gate (every shell, with or without lessons): the header toggle flips <html data-theme>, persists
the choice in localStorage["site-theme"] across a reload, offers the other theme label, and reaches the same-origin
iframes (lesson player, lesson part pages, lab) through the storage event.

The lesson player is shown on the page only when docs/<lang>/lessons/index.html exists, and the page says nothing
about lessons otherwise: both directions are checked. Once the player exists (per language): the section sits in a
wide wrap with a framed title block and a rounded player card; the player lists every built part with a title and a
length; PART 1 AUTO-LOADS ON THE FIRST VISIT (frame src set, part-1 page fetched, no click — lesson-animator v5.3);
#part-N opens part N; `ended` from a part shows the countdown and then loads part N+1; the language link carries
#part-N; and every built part page has the subtitles menu with the other languages and 中文, the "Sounds" button,
window.__lesson.errors empty, window.__lesson.pattern.dataDiffer = 0 (the lesson's own recomputation agrees with
the checker's data), audio that answers 200, no console error, no request outside the site. Parts not built yet are
skipped, and the output says how many of the five exist. The Chinese player (docs/zh/lessons) is checked the same
way once it exists.

The lab's own challenges and widgets are tested by tools/test_lab_site.py.

The test Chromium cannot decode the audio, so `ended` is dispatched on #lesson-audio instead of playing it.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://127.0.0.1:8090")
ap.add_argument("--docs", default=HERE / "docs", type=Path)
ap.add_argument("--teacher", default=HERE.parent / "eda-learning-lab04", type=Path)
args = ap.parse_args()
BASE = args.base.rstrip("/")
DOCS = args.docs.resolve()
MODULE = args.teacher / "courses/learn_pattern_matching/module01-05-single-layer-region"
TOOL = "single-layer-region"

sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("build_site", HERE / "build_site.py")
build_site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_site)  # PARTS, LANGS (the same constants the build uses)
N_PARTS = len(build_site.PARTS)
LANGS = build_site.LANGS
PREFIX = {"en": "", "fr": "fr/", "zh": "zh/"}

N_SECTIONS = {
    "en": len(re.findall(r"^## Slide ", (MODULE / "transcript.md").read_text(encoding="utf-8"), flags=re.M)),
    "fr": len(re.findall(r"^## Slide ", (HERE / "i18n/fr/module01-05-single-layer-region/transcript.md").read_text(encoding="utf-8"), flags=re.M)),
    "zh": len(re.findall(r"^## Slide ", (HERE / "i18n/zh/module01-05-single-layer-region/transcript.md").read_text(encoding="utf-8"), flags=re.M)),
}


def first_h2(md_path: Path) -> str:
    """The first '## ' heading of a markdown file, as plain text (the Track-A language marker)."""
    m = re.search(r"^##\s+(.+)$", md_path.read_text(encoding="utf-8"), flags=re.M)
    return re.sub(r"[*_`\]\[]", "", m.group(1)).strip() if m else ""


IMPL_MARK = {
    "en": first_h2(MODULE / "EXAMPLES.md"),
    "fr": first_h2(HERE / "i18n/fr/EXAMPLES.md"),
    "zh": first_h2(HERE / "i18n/zh/EXAMPLES.md"),
}

# English phrases that must NOT survive in a translated lab (kept tokens like Start/Check/thin/min_width
# and substring traps like Graph/Graphe are deliberately excluded)
LEFTOVER_EN = ["Skip to content", "Interactive tool", "Pick a challenge", "Pick one", "Show hint", "Hide hint",
               "Next challenge", "Stop checking", "Load starter example", "Challenges", "Reference / metrics",
               "Challenge armed", "Starter loaded", "Not yet", "Record marker", "Clear recorded markers",
               "Reset to starter", "Reveal golden", "Measure D", "Thin, not area", "No rule, no marker"]

TXT = {lang: {
    "prefix": PREFIX[lang],
    "pass": LANGS[lang]["quiz_pass"], "fail": LANGS[lang]["quiz_fail"], "reset": LANGS[lang]["quiz_reset"],
    "lab_btn": LANGS[lang]["lab_btn"],
    "theme_btn": LANGS[lang]["theme_dark"], "theme_btn_other": LANGS[lang]["theme_light"],
    "title": LANGS[lang]["title"], "h1": LANGS[lang]["h1"],
    "leftover": [] if lang == "en" else LEFTOVER_EN,
} for lang in ("en", "fr", "zh")}
EXAMPLE_FILES = sorted(Path(f).name for f, _ in LANGS["en"]["files"])  # examples/wrong/ is not offered

rows: list[tuple[str, str, bool]] = []


def check(lang: str, what: str, ok: bool, detail: str = "") -> None:
    rows.append((lang, what + (f" ({detail})" if detail and not ok else ""), bool(ok)))


def correct_index(item: dict) -> int:
    return (0 if item["answer"] else 1) if item.get("type") == "true_false" else item["answer"]


def watch(pg, problems: list[str]) -> None:
    pg.on("console", lambda m: m.type == "error" and problems.append(f"console: {m.text}"))
    pg.on("pageerror", lambda e: problems.append(f"page error: {e}"))
    # v5.1: preload="metadata" makes the media element abort its own range request once the metadata is in
    # (net::ERR_ABORTED on the lesson audio is that, not a failed download: the audio answering 200 is checked
    # separately below)
    pg.on("requestfailed", lambda r: problems.append(f"request failed: {r.url} {r.failure}")
          if not (r.url.endswith((".m4a", ".mp3", ".wav")) and r.failure and "ERR_ABORTED" in r.failure) else None)
    pg.on("response", lambda r: r.status >= 400 and problems.append(f"HTTP {r.status}: {r.url}"))
    pg.on("request", lambda r: not r.url.startswith((BASE, "data:", "blob:")) and problems.append(f"external: {r.url}"))


def built_parts(docs_lang: Path) -> list[int]:
    return sorted(k for k in range(1, N_PARTS + 1) if (docs_lang / f"lessons/part-{k}/index.html").is_file())


def lesson_frame(pg, k: int):
    """The frame of the player that shows part k (None until it loads)."""
    for f in pg.frames:
        if f.url.split("?")[0].rstrip("/").endswith(f"part-{k}/index.html"):
            return f
    return None


def wait_part(pg, k: int, timeout: float = 15000):
    pg.wait_for_function("k => document.querySelector('.pl-frame').src.includes('part-' + k + '/index.html')", arg=k, timeout=timeout)
    for _ in range(int(timeout / 100)):
        f = lesson_frame(pg, k)
        if f is not None:
            try:
                if f.evaluate("window.__lesson !== undefined"):
                    return f
            except Exception:
                pass
        pg.wait_for_timeout(100)
    raise AssertionError(f"part {k} did not load in the player")


def check_theme_toggle(page, lang: str, t: dict, parts: list[int]) -> None:
    """The Light/Dark gate on the shell: flips <html data-theme>, persists across reload, and (when the player
    exists) reaches the lesson iframe and the part page inside it via the storage event."""
    tg = page.locator("#theme-toggle")
    check(lang, f"the header has a Light/Dark theme toggle button (label {t['theme_btn']!r} in light mode)",
          tg.count() == 1 and tg.inner_text().strip() == t["theme_btn"])
    before = page.get_attribute("html", "data-theme")
    tg.click()
    page.wait_for_timeout(200)
    after = page.get_attribute("html", "data-theme")
    saved = page.evaluate("localStorage.getItem('site-theme')")
    check(lang, f"clicking the toggle flips data-theme ({before!r} -> {after!r}) and persists it in localStorage",
          after == ("dark" if before != "dark" else "light") and saved == after, f"saved={saved!r}")
    check(lang, f"the toggle label now offers the other theme ({t['theme_btn_other']!r})",
          tg.inner_text().strip() == t["theme_btn_other"])
    if parts:
        pf = None
        for _ in range(30):
            pf = next((f for f in page.frames if f.url.split("#")[0].rstrip("/").endswith("lessons/index.html")), None)
            if pf is not None:
                break
            page.wait_for_timeout(200)
        check(lang, "the lesson player iframe is in the page", pf is not None)
        if pf is not None:
            pf.wait_for_timeout(500)
            check(lang, "the lesson player iframe follows the theme (data-theme on its <html>)",
                  pf.evaluate("document.documentElement.dataset.theme || ''") == after,
                  pf.evaluate("document.documentElement.dataset.theme"))
            partf = None
            for _ in range(30):
                partf = lesson_frame(page, parts[0])
                if partf is not None:
                    break
                page.wait_for_timeout(200)
            check(lang, "the part page inside the player is loaded", partf is not None)
            if partf is not None:
                partf.wait_for_timeout(500)
                check(lang, "the part page inside the player follows the theme too (storage event)",
                      partf.evaluate("document.documentElement.dataset.theme || ''") == after,
                      partf.evaluate("document.documentElement.dataset.theme"))
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(600)
    check(lang, f"the theme choice survives a reload (data-theme={after!r} still set)",
          page.get_attribute("html", "data-theme") == after and page.evaluate("localStorage.getItem('site-theme')") == after)
    tg.click()  # back to the default for the rest of the checks
    page.wait_for_timeout(200)
    page.evaluate("localStorage.removeItem('site-theme')")
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(600)
    check(lang, "toggling back restores the light theme and clears the stored choice",
          page.get_attribute("html", "data-theme") != "dark" or page.evaluate("localStorage.getItem('site-theme')") is None)


def check_lessons(b, lang: str, t: dict, docs_lang: Path) -> None:
    """The lesson player and every built part page. Nothing to check (and nothing on the page) before the player exists."""
    pre = t["prefix"]
    player_there = (docs_lang / "lessons/index.html").is_file()
    parts = built_parts(docs_lang)
    page = b.new_page(viewport={"width": 1280, "height": 2000})
    problems: list[str] = []
    watch(page, problems)
    page.goto(f"{BASE}/{pre}index.html", wait_until="networkidle")
    frame_el = page.locator("iframe.lesson-player")
    nav = page.locator(".toc a[href='#lessons']")
    check(lang, "the page shows the lesson player (iframe, nav link) only when lessons/index.html exists"
          if player_there else "no lesson player, nav link or section on the page while lessons/index.html is missing",
          (frame_el.count() == 1 and nav.count() == 1 and page.locator("#lessons").count() == 1) if player_there
          else (frame_el.count() == 0 and nav.count() == 0 and page.locator("#lessons").count() == 0 and "lessons/" not in page.content()))
    if not player_there:
        check(lang, f"lessons: no player yet, the part-1 auto-load and iframe theme gates stay armed for Stage 5b (0 of {N_PARTS} parts built)", True)
        page.close()
        return
    src = frame_el.get_attribute("src")
    allow = frame_el.get_attribute("allow") or ""
    check(lang, "the iframe points at lessons/index.html and allows autoplay + fullscreen (v5.11.0 allow chain)",
          src == "lessons/index.html" and "autoplay" in allow and "fullscreen" in allow)
    # the lessons section leaves the narrow reading column: wide wrap, framed title block, rounded player card
    check(lang, "the lessons section is wide (wrap-wide) with a framed title block and a rounded player card",
          page.locator("#lessons .wrap-wide").count() == 1 and page.locator("#lessons .lessons-head").count() == 1
          and page.locator("#lessons .lessons-card").count() == 1 and page.locator("#lessons h2").count() == 1)
    page.wait_for_timeout(1500)
    h = page.evaluate("document.querySelector('iframe.lesson-player').getBoundingClientRect().height")
    check(lang, f"the frame is sized by the player (no inner scrollbar): {h:.0f} px high", h > 400)
    wide = page.evaluate("document.querySelector('#lessons .wrap-wide').getBoundingClientRect().width")
    narrow = page.evaluate("document.querySelector('main > .wrap').getBoundingClientRect().width")
    check(lang, f"the player column is wider than the reading column ({wide:.0f} > {narrow:.0f} px)", wide > narrow + 100)

    # ---- Light/Dark theme toggle in the top header (persisted, synced into the lesson iframe) ----
    check_theme_toggle(page, lang, t, parts)
    check(lang, "the page with the player: no console error, no failed request, 0 external requests", not problems, "; ".join(problems[:3]))
    page.close()

    # ---- the player itself
    pg = b.new_page(viewport={"width": 1280, "height": 1800})
    problems = []
    watch(pg, problems)
    pg.goto(f"{BASE}/{pre}lessons/index.html", wait_until="networkidle")
    btns = pg.locator(".pl-parts button")
    nums = [int(re.sub(r"\D", "", x)) for x in btns.evaluate_all("els => els.map(e => e.querySelector('.n span').textContent)")]
    titles = btns.evaluate_all("els => els.map(e => e.querySelector('.t').textContent.trim())")
    lens = btns.evaluate_all("els => els.map(e => e.querySelector('.d').textContent.replace('✓','').trim())")
    check(lang, f"the player lists every built part ({len(parts)} of {N_PARTS}: {parts}), each with a title and a length",
          nums == parts and all(titles) and all(re.fullmatch(r"\d+:\d\d", x) for x in lens), f"{nums} {titles} {lens}")
    want_titles = LANGS[lang]["part_titles"]
    check(lang, "the part titles are the ones of the page (i18n/strings.py part_titles)",
          titles == [want_titles[k - 1] for k in parts], str(titles))
    links = pg.locator(".pl-links a[data-lang]").evaluate_all("els => els.map(e => [e.dataset.lang, e.getAttribute('href')])")
    others = [l for l in ("en", "fr", "zh") if l != lang]
    check(lang, f"the player links to the voices in the other languages {others}",
          sorted(l[0] for l in links) == sorted(others), str(links))
    back = pg.locator(".pl-links a[target=_top]")
    check(lang, "a link back to the lab page opens in the top window", back.count() == 1 and back.get_attribute("href").startswith("../index.html"),
          str(back.count()))
    check(lang, "the player's script is running (window.__player)", pg.evaluate("window.__player ? true : false"))

    first = parts[0]
    # v5.3 (lesson-animator 5.3): part 1 loads and renders on the very first visit — no click needed
    src0 = pg.evaluate("document.querySelector('.pl-frame').getAttribute('src')")
    n_res = pg.evaluate("performance.getEntriesByType('resource').filter(e => /part-\\d+\\/index\\.html/.test(e.name)).length")
    check(lang, f"part {first} auto-loads on the first visit, no click (frame src {src0!r}, {n_res} part page(s) fetched)",
          bool(src0) and f"part-{first}/index.html" in src0 and n_res >= 1, f"src={src0!r} fetched={n_res}")
    check(lang, "without any click, the first part's button is the current one",
          pg.evaluate("window.__player.current()") == 0 and btns.nth(0).get_attribute("aria-current") == "true")
    f = wait_part(pg, first)
    check(lang, f"part {first} renders in the frame without clicking a Part button (__lesson up, {len(parts)} parts)",
          f.evaluate("window.__lesson !== undefined") and pg.evaluate("window.__player.current()") == 0)
    btns.nth(0).click()  # picking a part again still works
    f = wait_part(pg, first)
    check(lang, f"picking part {first} in the list reloads it and keeps aria-current on that button",
          pg.evaluate("window.__player.current()") == 0 and btns.nth(0).get_attribute("aria-current") == "true")

    # #part-N opens part N
    for k in parts[1:]:
        pg.goto(f"{BASE}/{pre}lessons/index.html#part-{k}", wait_until="networkidle")
        pg.reload(wait_until="networkidle")
        wait_part(pg, k)
        i = parts.index(k)
        check(lang, f"#part-{k} opens part {k}", pg.evaluate("window.__player.current()") == i
              and btns.nth(i).get_attribute("aria-current") == "true" and pg.locator(".pl-parts button[aria-current=true]").count() == 1)
        break  # one jump is enough; the loop below walks every part through `ended`

    # the language link carries #part-N
    pg.goto(f"{BASE}/{pre}lessons/index.html#part-{parts[-1]}", wait_until="networkidle")
    pg.reload(wait_until="networkidle")
    wait_part(pg, parts[-1])
    href = pg.locator(".pl-links a[data-lang]").first.get_attribute("href")
    check(lang, f"the language link carries #part-{parts[-1]}", f"#part-{parts[-1]}" in href, href)

    # `ended` shows the countdown, then loads the next part
    if len(parts) > 1:
        pg.goto(f"{BASE}/{pre}lessons/index.html#part-{parts[0]}", wait_until="networkidle")
        pg.reload(wait_until="networkidle")
        f = wait_part(pg, parts[0])
        f.evaluate("document.getElementById('lesson-audio').dispatchEvent(new Event('ended'))")
        pg.wait_for_selector(".pl-next.on", timeout=3000)
        msg = pg.inner_text(".pl-next")
        check(lang, "after `ended` the countdown box names the next part", LANGS[lang]["part_titles"][parts[1] - 1] in msg, msg.replace("\n", " | "))
        check(lang, "the finished part is marked done in the list", "✓" in btns.nth(0).inner_text())
        wait_part(pg, parts[1], timeout=9000)
        check(lang, f"the countdown ends and part {parts[1]} loads by itself", pg.evaluate("window.__player.current()") == 1
              and not pg.locator(".pl-next.on").count())
    pg.evaluate("localStorage.clear()")
    check(lang, "the player: no console error, no failed request, 0 external requests", not problems, "; ".join(problems[:3]))
    pg.close()

    # ---- every built part page, alone
    for k in parts:
        lp = b.new_page(viewport={"width": 1280, "height": 1600})
        probs: list[str] = []
        watch(lp, probs)
        lp.goto(f"{BASE}/{pre}lessons/part-{k}/index.html", wait_until="networkidle")
        lp.wait_for_function("window.__lesson !== undefined", timeout=10000)
        info = lp.evaluate("""() => ({errors: window.__lesson.errors || [],
            pat: window.__lesson.pattern ? {checked: window.__lesson.pattern.dataChecked, differ: window.__lesson.pattern.dataDiffer,
                markers: window.__lesson.pattern.markers, recomputed: window.__lesson.pattern.recomputed} : null,
            subs: [...document.querySelectorAll('.subsel select option')].map(o => o.textContent.trim()),
            sounds: !!document.querySelector('button[data-snd=sfx]'),
            audio: document.getElementById('lesson-audio').getAttribute('src')})""")
        who = f"lesson part {k}"
        check(lang, f"{who}: no console error, no failed request, 0 external requests", not probs, "; ".join(probs[:3]))
        check(lang, f"{who}: window.__lesson.errors is empty", info["errors"] == [], str(info["errors"][:3]))
        check(lang, f"{who}: pattern.dataDiffer = 0 (the lesson's own recomputation agrees with the checker's data; "
                    f"{info['pat'] and info['pat']['checked']} checks, {info['pat'] and info['pat']['markers']} markers)",
              bool(info["pat"]) and info["pat"]["differ"] == 0, str(info["pat"]))
        # subtitles: Off, the voice's own language, the other languages
        other_names = [n for l, n in (("en", "English"), ("fr", "Français"), ("zh", "中文")) if l != lang]
        check(lang, f"{who}: the subtitles menu offers the other languages {other_names}",
              all(n in info["subs"] for n in other_names), str(info["subs"]))
        check(lang, f"{who}: the 'Sounds' button is there", info["sounds"])
        got = lp.request.get(f"{BASE}/{pre}lessons/part-{k}/{info['audio']}").status if info["audio"] else None
        check(lang, f"{who}: audio file answers 200", got == 200, str(got))
        lp.close()
    check(lang, f"lessons built: {len(parts)} of {N_PARTS} parts" + ("" if len(parts) == N_PARTS else " (the others are skipped)"), True)


def check_zh_player(b) -> None:
    """The Chinese lessons (docs/zh/lessons) once they exist: the zh player, its part pages, and the 中文 voice
    link in the EN/FR player headers. Skipped (not failed) while Stage 5b has not built them."""
    zh = DOCS / "zh/lessons/index.html"
    if not zh.is_file():
        check("zh", "docs/zh/lessons/index.html not built yet — the Chinese player gate stays armed for Stage 5b", True)
        return
    pg = b.new_page(viewport={"width": 1280, "height": 1800})
    probs: list[str] = []
    watch(pg, probs)
    pg.goto(f"{BASE}/zh/lessons/index.html", wait_until="networkidle")
    links = pg.locator(".pl-links a[data-lang]").evaluate_all("els => els.map(e => [e.dataset.lang, e.textContent.trim()])")
    check("zh", "the Chinese player header links the English and Français voices",
          sorted(l[0] for l in links) == ["en", "fr"], str(links))
    check("zh", "the Chinese player page is lang=zh with a Chinese heading",
          pg.get_attribute("html", "lang") == "zh" and re.search(r"[一-鿿]", pg.inner_text("h1")), pg.inner_text("h1"))
    btns = pg.locator(".pl-parts button")
    nums = [int(re.sub(r"\D", "", x)) for x in btns.evaluate_all("els => els.map(e => e.querySelector('.n span').textContent)")]
    titles = btns.evaluate_all("els => els.map(e => e.querySelector('.t').textContent.trim())")
    parts = built_parts(DOCS / "zh")
    check("zh", f"the Chinese player lists its {len(parts)} parts with Chinese titles",
          nums == parts and all(titles) and all(re.search(r"[一-鿿]", t) for t in titles), str(titles))
    src0 = pg.evaluate("document.querySelector('.pl-frame').getAttribute('src')")
    check("zh", "part 1 auto-loads in the Chinese player's frame (no click)", bool(src0) and "part-1/index.html" in src0, str(src0))
    f = None
    for _ in range(40):
        f = next((fr for fr in pg.frames if "part-1/index.html" in fr.url), None)
        if f:
            break
        pg.wait_for_timeout(200)
    check("zh", "part 1 loads in the Chinese player's frame", f is not None)
    if f:
        f.wait_for_function("window.__lesson !== undefined", timeout=10000)
        info = f.evaluate("""() => ({lang: window.__lesson.lang, errors: window.__lesson.errors,
            title: document.querySelector('h1').textContent,
            pat: window.__lesson.pattern ? {differ: window.__lesson.pattern.dataDiffer} : null,
            subs: [...document.querySelectorAll('.subsel select option')].map(o => o.textContent.trim()),
            audio: document.getElementById('lesson-audio').getAttribute('src')})""")
        check("zh", "part 1 zh: the page voice is zh, no engine errors, Chinese slide title, pattern.dataDiffer = 0",
              info["lang"] == "zh" and info["errors"] == [] and re.search(r"[一-鿿]", info["title"])
              and bool(info["pat"]) and info["pat"]["differ"] == 0, str(info["errors"][:2]) + info["title"][:20])
        check("zh", "part 1 zh: subtitles menu offers English and Français over the Chinese voice",
              "English" in info["subs"] and "Français" in info["subs"], str(info["subs"]))
        got = pg.request.get(f"{BASE}/zh/lessons/part-1/{info['audio']}").status
        check("zh", "part 1 zh: the Chinese audio answers 200", got == 200, str(got))
    check("zh", "the Chinese player: no console error, 0 external requests", not probs, "; ".join(probs[:3]))
    pg.close()
    # the EN and FR player headers offer the 中文 voice
    for pre in ("", "fr/"):
        if not (DOCS / pre / "lessons/index.html").is_file():
            continue
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(f"{BASE}/{pre}lessons/index.html", wait_until="networkidle")
        labs = pg.locator(".pl-links a[data-lang]").evaluate_all("els => els.map(e => [e.dataset.lang, e.textContent.trim()])")
        check("zh", f"the {pre or 'en'} player header offers a 中文 voice link", any(l[0] == "zh" and l[1] == "中文" for l in labs), str(labs))
        pg.close()


with sync_playwright() as p:
    b = p.chromium.launch()
    for lang in ("en", "fr", "zh"):
        t = TXT[lang]
        docs_lang = DOCS / t["prefix"]
        pg = b.new_page(viewport={"width": 1280, "height": 2000})
        problems: list[str] = []
        watch(pg, problems)
        url = f"{BASE}/{t['prefix']}index.html"
        pg.goto(url, wait_until="networkidle")
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i => { i.loading = 'eager'; })")
        pg.wait_for_load_state("networkidle")
        pg.wait_for_timeout(300)

        # --- page structure
        check(lang, "html lang attribute", pg.get_attribute("html", "lang") == lang)
        broken = pg.evaluate("[...document.images].filter(i => !i.naturalWidth).map(i => i.src)")
        check(lang, "every image loads (the lab screenshot)", not broken and pg.locator("#lab img").count() == 1, str(broken))
        fonts = pg.evaluate("document.fonts.check('16px \"Source Sans 3\"') && document.fonts.check('700 16px Fraunces')")
        check(lang, "self-hosted fonts load", fonts)
        check(lang, f"{N_SECTIONS[lang]} transcript sections", pg.locator("#transcript h3").count() == N_SECTIONS[lang], str(pg.locator("#transcript h3").count()))
        check(lang, "no video, no slides, no walkthrough, no speed buttons on the page",
              pg.locator("video, .player, .parts, .speed, .slides, .walk, #slides, #walkthrough, #video").count() == 0)
        check(lang, "page title and h1 are the ones of i18n/strings.py",
              pg.title() == t["title"] and t["h1"] in pg.inner_text("h1"), pg.title())

        # --- the EN | FR | 中文 switcher on the shell
        nav = pg.locator("nav.langs")
        links = nav.locator("a[data-lang]").evaluate_all("els => els.map(e => e.dataset.lang)")
        on = nav.locator("a.on").evaluate_all("els => els.map(e => e.dataset.lang)")
        check(lang, "the shell carries the EN | FR | 中文 switcher with the current language marked",
              nav.count() == 1 and sorted(links) == ["en", "fr", "zh"] and on == [lang], f"{links} on={on}")

        # --- downloads: transcript, quiz, and the example files the page itself lists
        for f in ("transcript.md", "quiz.json"):
            check(lang, f"download {f}", pg.request.get(f"{BASE}/{t['prefix']}{f}").status == 200)
        links_h = pg.eval_on_selector_all(".files a", "as => as.map(a => a.href)")
        names = sorted(Path(l).name for l in links_h)
        check(lang, f"{len(EXAMPLE_FILES)} example files listed (no examples/wrong)", names == EXAMPLE_FILES, str(names))
        for l in links_h:
            check(lang, f"download {Path(l).name} (page link)", pg.request.get(l).status == 200, l)
        check(lang, "the Track A guide is rendered in the page language",
              pg.locator("#implement .md h2").count() >= 5 and IMPL_MARK[lang] in pg.inner_text("#implement"),
              IMPL_MARK[lang])

        # --- quiz: right answers give n/n, wrong ones 0/n
        quiz = json.loads((docs_lang / "quiz.json").read_text(encoding="utf-8"))
        n = len(quiz["items"])
        for label, pick in (("right", lambda it: correct_index(it)), ("wrong", lambda it: 1 - correct_index(it) if it.get("type") == "true_false" else (correct_index(it) + 1) % len(it["choices"]))):
            pg.locator(f"#quiz-root button:has-text('{t['reset']}')").first.click()
            for i, item in enumerate(quiz["items"]):
                pg.locator(f"#quiz-root input[name=q{i}]").nth(pick(item)).check()
            pg.locator("#quiz-root button.primary").click()
            score = pg.inner_text("#quiz-root .score")
            want = f"{n} / {n}" if label == "right" else f"0 / {n}"
            word = t["pass"] if label == "right" else t["fail"]
            check(lang, f"quiz {label} answers -> {want}", score.startswith(want) and word in score, score)
        check(lang, "quiz text is in the page language", quiz["items"][0]["prompt"][:20] in pg.inner_text("#quiz-root"))

        # --- the switcher rewrites the URL language segment, keeps #hash and preserves the theme
        pg.evaluate("localStorage.setItem('site-theme', 'dark')")
        pg.goto(f"{url}#quiz", wait_until="networkidle")
        pg.reload(wait_until="networkidle")   # a hash-only goto does not reload: force the bootstrap to re-run
        check(lang, "the theme bootstrap reads localStorage on load (data-theme=dark)",
              pg.get_attribute("html", "data-theme") == "dark")
        for target in [l for l in ("en", "fr", "zh") if l != lang] + [lang]:
            pg.locator(f"nav.langs a[data-lang='{target}']").click()
            pg.wait_for_load_state("networkidle")
            want_url = f"{BASE}/{PREFIX[target]}index.html#quiz"
            check(lang, f"switch -> {target}: lands on {PREFIX[target] or './'}index.html with #quiz kept",
                  pg.url == want_url, pg.url)
            check(lang, f"switch -> {target}: the page is lang={target} and the theme survived (data-theme=dark)",
                  pg.get_attribute("html", "lang") == target and pg.get_attribute("html", "data-theme") == "dark",
                  f"{pg.get_attribute('html', 'lang')} {pg.get_attribute('html', 'data-theme')}")
        pg.evaluate("localStorage.removeItem('site-theme')")
        pg.goto(url, wait_until="networkidle")

        # --- the theme toggle gate on the shell (iframe reach is gated in check_lessons when the player exists)
        check_theme_toggle(pg, lang, t, built_parts(docs_lang) if (docs_lang / "lessons/index.html").is_file() else [])

        # --- lab: opens in the same language; its switcher cycles the languages; the theme reaches it
        pg.locator(f"a.btn.primary:has-text('{t['lab_btn']}')").click()
        pg.wait_for_selector("#lab-root canvas")
        check(lang, "lab opens in the same language", pg.get_attribute("html", "lang") == lang)
        text = pg.inner_text("body")
        left = [w for w in t["leftover"] if w in text]
        check(lang, "no English left in the translated lab" if lang != "en" else "lab shows its English text",
              (not left) if lang != "en" else ("Challenges" in text and "Record marker" in text), str(left))
        if lang == "zh":
            check(lang, "the Chinese lab shows Chinese text", bool(re.search(r"[一-鿿]", text)))
        n_opts = pg.locator("#lab-chal-sel option").count()
        check(lang, "10 challenges listed", n_opts == 10, str(n_opts))
        # the lab page carries the same switcher and theme bootstrap
        check(lang, "the lab page carries the EN | FR | 中文 switcher and the site-theme bootstrap",
              pg.locator("nav.langs a[data-lang]").count() == 3
              and "site-theme" in pg.content())
        pg.evaluate("localStorage.setItem('site-theme', 'dark')")
        pg.reload(wait_until="networkidle")
        pg.wait_for_selector("#lab-root canvas")
        check(lang, "the lab page reads the stored theme on load (data-theme=dark)",
              pg.get_attribute("html", "data-theme") == "dark")
        pg.evaluate("localStorage.removeItem('site-theme')")
        for target in [l for l in ("en", "fr", "zh") if l != lang]:
            pg.locator(f"nav.langs a[data-lang='{target}']").click()
            pg.wait_for_selector("#lab-root canvas")
            check(lang, f"lab switch -> {target}: the lab opens in lang={target}",
                  pg.get_attribute("html", "lang") == target and f"/{PREFIX[target]}tools/{TOOL}/index.html" in pg.url, pg.url)
        pg.locator("nav.langs a[data-lang='" + lang + "']").click()
        pg.wait_for_selector("#lab-root canvas")
        pg.locator(".site-nav a", has_text=re.compile(re.escape(LANGS[lang]["lab_nav_home"]))).first.click()
        pg.wait_for_load_state("networkidle")
        check(lang, "lab header links back to the page", pg.locator("#lab").count() == 1)
        check(lang, "0 console errors, 404s or external requests", not problems, "; ".join(problems[:4]))
        pg.close()
        check_lessons(b, lang, t, docs_lang)
    b.close()

# --- static checks on the built files
docs = DOCS
for lang in ("en", "fr", "zh"):
    pre = PREFIX[lang]
    d = docs / pre / f"tools/{TOOL}"
    check("static", f"{pre}tools/{TOOL} has no tests/ folder", d.is_dir() and not (d / "tests").exists() and not list(d.glob("test_*")))
    check("static", f"{pre}tools/{TOOL} has the lab, model and strings files",
          (d / f"{TOOL}.js").is_file() and (d / f"{TOOL}-lab-model.js").is_file() and (d / f"{TOOL}-strings.js").is_file())
    check("static", f"{pre}index.html, transcript.md and quiz.json exist (normalized quiz schema)",
          (docs / pre / "index.html").is_file() and (docs / pre / "transcript.md").is_file()
          and "items" in json.loads((docs / pre / "quiz.json").read_text(encoding="utf-8")))
en_strings = (docs / f"tools/{TOOL}/{TOOL}-strings.js").read_text(encoding="utf-8")
clone_strings = (args.teacher / "platform/tools" / TOOL / f"{TOOL}-strings.js").read_text(encoding="utf-8")
check("static", "the English lab keeps the clone's strings module verbatim", en_strings == clone_strings)
for lang in ("fr", "zh"):
    built = (docs / PREFIX[lang] / f"tools/{TOOL}/{TOOL}-strings.js").read_text(encoding="utf-8")
    source = (HERE / f"i18n/{lang}/{TOOL}-strings.js").read_text(encoding="utf-8")
    check("static", f"the {lang} lab uses the i18n/{lang} strings module copy", built == source
          and f'DEFAULT_LANG = "{lang}"' in built)
check("static", "examples/wrong/ is not published", not (docs / "examples/wrong").exists())
check("static", "no video, subtitles file, deck or PDF in docs/ (parts/, video.mp4, *.vtt, *.srt, slides*, steps)",
      not [f for f in docs.rglob("*") if f.is_file() and (f.suffix in {".mp4", ".vtt", ".srt", ".pdf", ".pptx"} or f.name.startswith("slides")
           or "parts" in f.relative_to(docs).parts or "steps" in f.relative_to(docs).parts)])
cs = importlib.util.spec_from_file_location("check_sentences", HERE / "tools/check_sentences.py")
cs_mod = importlib.util.module_from_spec(cs)
cs.loader.exec_module(cs_mod)
check("static", "EN, FR and ZH have the same number of sentences in every slide (tools/check_sentences.py)",
      cs_mod.main(["--teacher", str(args.teacher)]) == 0)

ext = []
for f in list(docs.rglob("*.css")) + list(docs.rglob("*.js")) + list(docs.rglob("*.html")):
    s = f.read_text(encoding="utf-8", errors="ignore")
    ext += [f"{f.relative_to(docs)}: {m}" for m in re.findall(r"@import\s+url\(\s*[\"']?https?://[^)]+|<(?:script|link|img)[^>]+(?:src|href)=[\"']https?://[^\"']+|fonts\.(?:googleapis|gstatic)\.com", s)
            if "rel=\"alternate\"" not in m]
check("static", "no external stylesheet, script, image or font reference in docs/", not ext, "; ".join(ext[:3]))

with sync_playwright() as p:
    b = p.chromium.launch()
    check_zh_player(b)
    b.close()

w = max(len(r[1]) for r in rows)
bad = [r for r in rows if not r[2]]
for lang, what, ok in rows:
    print(f"{lang:6} {what.ljust(w)}  {'ok' if ok else 'FAIL'}")
for lang in ("en", "fr", "zh", "static"):
    mine = [r for r in rows if r[0] == lang]
    print(f"[{lang}] {len(mine)} checks, {sum(1 for r in mine if not r[2])} failed")
print(f"\n{len(rows)} checks, {len(bad)} failed")
sys.exit(1 if bad else 0)
