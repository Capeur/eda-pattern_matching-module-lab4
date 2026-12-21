#!/usr/bin/env python3
"""Playwright test of the BUILT trilingual site's Lab 04 browser lab ("Single-layer region (width)"),
ported from the teacher clone's platform/tools/single-layer-region/tests/test_lab_playwright.py.

It runs the clone test's cases against the built site — docs/ (EN), docs/fr/ (FR), docs/zh/ (ZH) — which
must be served EXTERNALLY first (this test starts no HTTP server):

    /home/capeur/eda-venv/bin/python /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090
    (run from this repo's root, in another shell; then open http://127.0.0.1:8090/)

CLI:
    /home/capeur/eda-venv/bin/python tools/test_lab_site.py [--base http://127.0.0.1:8090]
                                                            [--lang en|fr|zh|all] [--headed]
Exit 0 = 0 FAIL. Prints one PASS/FAIL line per check and a final "N checks, M failed" summary.

Per language L (prefix "" / "fr/" / "zh/", lab URL {BASE}/{prefix}tools/single-layer-region/index.html —
no ?lang parameter: each built strings module sets DEFAULT_LANG to its own language):
  - html lang == L; no console error / pageerror / requestfailed / HTTP >= 400 / request outside BASE
    (data: and blob: ignored; favicon.ico ignored — headed Chromium fetches it and a 404 is benign);
  - the model challenges listed in #lab-chal-sel with the derived level words and titles, and the derived
    chrome labels (Start/Restart, Check, Show/Hide hint, Next, Stop, picker label, cleared word, hint
    strong word, panel headings, idle/armed/starter-loaded/pass/fail status words, S.starterButton on the
    starter button — not the clustering-ui fallback);
  - per challenge: 0 pass on load (starter preset), on Start, on Reset-to-starter, on the study reveal and
    on reveal+edit — the anti-gaming invariant; Check on an empty marker list must never throw;
  - positives (measure-d via a REAL canvas click through window.__lab + the model's chipToCanvas mapping,
    record-d, golden-all-shapes, equal-limit, area-pitfall, per-layer, no-rule-skip, input-order,
    limit-flip, measure-b-equality) asserting the status element gets the "pass" class and the derived
    pass word; negatives (wrong shape, record without measuring, record refused on a pass, missing
    records, reversed marker order, ...) asserting the "fail" class and the derived fail word;
  - the five pedagogy widgets with their derived labels (min_width slider + live flip badge, trace table,
    replay stepper, rule checklist, forbidden zones pixel-sampled on the canvas) and the purity invariant
    (operating every widget leaves window.__lab.state() byte-identical, acted=false, Check still fails);
  - the metrics panel lines, derived from the built strings module with the same fill() placeholder logic
    as the clone test;
  - leftover-language check: for fr/zh the English phrases of LEFTOVER_EN are absent from the lab body
    text (sampled via textContent snapshots at key moments), and the language's own text is present
    (fr: the built S.starterButton; zh: CJK characters).

Every expectation is read from the BUILT files so the test adapts to whatever the translations say —
nothing French or Chinese is hardcoded: the model and the strings module via node (S = STRINGS[DEFAULT_LANG],
CHALLENGE_IDS, CHALLENGES -> instance/level, INSTANCES with shapes/chip/minWidth/sliderLayer, golden
markers and trace rows computed by the model itself), the shared chrome assets/clustering-ui.js and the
model's level words by single-line regexes (the file may use CRLF; each snippet sits within one line),
and the marker-list format from the built tool JS (markerListText) for the metrics {list} placeholders.

Adaptations vs the clone test: no server is started; the canvas selector is "#lab-root canvas" (built
page) instead of ".tool-layout canvas"; pass/fail is asserted from the status class AND the derived word
(ZH even translates Start/Check in the chrome); "0 pass on load" is exercised per challenge through the
starter button; reveal+edit is generalized from record-d to every challenge; the FR smoke becomes the
per-language loop plus the leftover-language check.

Needs: pip install playwright && python3 -m playwright install chromium, and node (meta dump).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parents[1]      # the site repo root (this file lives in tools/)
DOCS = (HERE / "docs").resolve()
TOOL = "single-layer-region"
LANG_PREFIX = {"en": "", "fr": "fr/", "zh": "zh/"}
VIEWPORT = {"width": 1400, "height": 3000}

# English phrases that must be ABSENT from the fr/zh lab body text. Deliberately NOT included:
# "Start", "Check", "thin", "min_width", "Graph" — they may legitimately stay or be substrings of
# translations. "Load starter example" is the chrome fallback, never rendered (the tool passes
# S.starterButton), so it is absent in every language, EN included.
LEFTOVER_EN = [
    "Skip to content", "Interactive tool", "Pick a challenge", "Pick one", "Show hint", "Hide hint",
    "Next challenge", "Stop checking", "Load starter example", "Challenges", "Reference / metrics",
    "Challenge armed", "Starter loaded", "Not yet", "Record marker", "Clear recorded markers",
    "Reset to starter", "Reveal golden", "Measure D", "Thin, not area", "No rule, no marker",
]

results: list[tuple[str, bool]] = []


def record(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, bool(ok)))
    line = f"{'PASS' if ok else 'FAIL'}  {name}"
    if detail:
        line += f"  {detail}"
    print(line)


def fill(tpl: str, **kw) -> str:
    """Same placeholder logic as the clone test: {word} -> kw[word], missing -> ""."""
    return re.sub(r"\{(\w+)\}", lambda m: str(kw.get(m.group(1), "")), tpl)


def lab_meta(model_path: Path, strings_path: Path) -> dict:
    """Challenge ids, levels, instances (shapes/chip/minWidth/sliderLayer), golden markers, trace rows
    and the page's own strings (S = STRINGS[DEFAULT_LANG]), read from the BUILT files via node."""
    code = (
        "const M = await import(process.argv[1]);"
        "const S = await import(process.argv[2]);"
        "const L = S.DEFAULT_LANG;"
        "console.log(JSON.stringify({"
        "lang: L,"
        "ids: M.CHALLENGE_IDS,"
        "levels: Object.fromEntries(M.CHALLENGES.map((c) => [c.id, c.level])),"
        "challengeInstance: Object.fromEntries(M.CHALLENGES.map((c) => [c.id, c.instance])),"
        "instances: Object.fromEntries(M.INSTANCE_IDS.map((id) => [id, {"
        "chip: M.INSTANCES[id].chip,"
        "sliderLayer: M.INSTANCES[id].sliderLayer,"
        "minWidth: M.INSTANCES[id].minWidth,"
        "shapes: M.INSTANCES[id].shapes,"
        "golden: M.matchWidth(M.INSTANCES[id].shapes, M.INSTANCES[id].minWidth, null),"
        "trace: M.shapeTrace(M.INSTANCES[id].shapes, M.INSTANCES[id].minWidth, null)}])),"
        "strings: S.STRINGS[L]}));"
    )
    proc = subprocess.run(
        ["node", "--input-type=module", "-e", code, model_path.as_uri(), strings_path.as_uri()],
        capture_output=True, text=True, timeout=60,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"node meta failed for {model_path}: {proc.stderr[:1000]}")
    return json.loads(proc.stdout)


def chrome_words(path: Path) -> dict:
    """Derive every chrome word from the BUILT shared chrome (assets/clustering-ui.js) of this
    language. Single-line regexes: the file may use CRLF, but each snippet sits within one line."""
    js = path.read_text(encoding="utf-8")

    def one(pattern: str) -> str:
        m = re.search(pattern, js)
        if not m:
            raise RuntimeError(f"chrome snippet not found in {path}: /{pattern}/")
        return m.group(1)

    def two(pattern: str) -> tuple[str, str]:
        m = re.search(pattern, js)
        if not m:
            raise RuntimeError(f"chrome snippet not found in {path}: /{pattern}/")
        return m.group(1), m.group(2)

    idle_words = re.findall(r'setStatus\("idle", "([^"]+)"\)', js)
    if not idle_words:
        raise RuntimeError(f'no setStatus("idle", ...) found in {path}')
    restart_label, start_label = two(
        r'id="lab-chal-start">\$\{state\.challengeOn \? "([^"]+)" : "([^"]+)"\}')
    hide_label, show_label = two(
        r'id="lab-chal-hint"[^>]*>\$\{state\.challengeHint \? "([^"]+)" : "([^"]+)"\}')
    panel_h2s = re.findall(r'el\("h2", \{ text: "([^"]+)" \}\)', js)
    if len(panel_h2s) != 2:
        raise RuntimeError(f"expected 2 panel h2 snippets in {path}, got {panel_h2s}")
    return {
        "passWord": one(r'setStatus\("pass", "([^"]+)"\)'),
        "failWord": one(r'setStatus\("fail", "([^"]+)"\)'),
        "idleWord": one(r'statusText: "([^"]+)"'),
        "idleWords": idle_words,
        "armedWord": idle_words[0],                       # first setStatus("idle", ...)
        "starterWord": idle_words[1] if len(idle_words) > 1 else None,
        "startLabel": start_label,                        # group 2: challenge off
        "restartLabel": restart_label,                    # group 1: challenge on
        "checkBtn": one(r'id="lab-chal-check"[^>]*>([^<]+)</button>'),
        "hintShow": show_label,                           # group 2
        "hintHide": hide_label,                           # group 1
        "nextBtn": one(r'id="lab-chal-next"[^>]*>([^<]+)<'),
        "stopBtn": one(r'id="lab-chal-stop"[^>]*>([^<]+)<'),
        "pickOne": one(r'<label for="lab-chal-sel">([^<]+)<'),
        "clearedWord": one(r'\$\{challenges\.length\} ([^<]+)</span>'),
        "hintStrong": one(r'chal-hint"><strong>([^<]+)</strong>'),
        "panelH2s": panel_h2s,
        "starterFallback": one(r'opts\.starterButtonLabel \|\| "([^"]+)"'),
    }


def level_words(model_path: Path) -> list[str]:
    """Unique challenge level words of the BUILT model file, in order of first appearance."""
    seen: list[str] = []
    for w in re.findall(r'level: "([^"]+)"', model_path.read_text(encoding="utf-8")):
        if w not in seen:
            seen.append(w)
    return seen


def marker_format(tool_js_path: Path) -> tuple[str, str]:
    """The marker-list item template and join separator, extracted from the BUILT tool JS
    (markerListText), so the expected metrics {list} strings are derived, not hardcoded.
    Returns a Python format template with {id} {value} {limit} plus the separator."""
    js = tool_js_path.read_text(encoding="utf-8")
    m = re.search(r"markers\.map\(\(m\) => `([^`]+)`\)\.join\(\"([^\"]*)\"\)", js)
    if not m:
        raise RuntimeError(f"markerListText format not found in {tool_js_path}")
    tpl = m.group(1).replace("${m.shapes[0]}", "{id}")
    tpl = re.sub(r"\$\{m\.(\w+)\}", r"{\1}", tpl)
    return tpl, m.group(2)


def marker_list_text(markers: list[dict], tpl: str, sep: str) -> str:
    return sep.join(tpl.format(id=m["shapes"][0], value=m["value"], limit=m["limit"]) for m in markers)


def thin_of(s: dict) -> int:
    return min(s["x1"] - s["x0"], s["y1"] - s["y0"])


def limit_scan(inst: dict, slider: int) -> dict:
    """Mirror of the model's limitScan on the node-dumped instance data (a pure view): the shapes
    whose verdict flips between the rule limit and the slider limit on the instance's slider layer,
    the markers at the slider limit, and how many of the layer's shapes pass there."""
    layer = inst["sliderLayer"]
    rule = inst["minWidth"].get(layer)
    shapes = [s for s in inst["shapes"] if s["layer"] == layer]
    flips = []
    if rule is not None:
        for s in shapes:
            t = thin_of(s)
            if (t < rule) != (t < slider):
                flips.append({"id": s["id"], "thin": t, "atRule": t < rule})
    markers = [{"shapes": [s["id"]], "value": thin_of(s), "limit": slider}
               for s in shapes if thin_of(s) < slider]
    return {"layer": layer, "rule": rule, "slider": slider, "flips": flips, "markers": markers,
            "n": len(shapes), "nPass": sum(1 for s in shapes if thin_of(s) >= slider)}


def replay_steps(inst: dict) -> list[dict]:
    """Mirror of the model's matchPrefixes on the dumped trace rows (the replay stepper steps)."""
    steps = [{"k": 0, "shape": None, "verdict": None, "thin": None, "limit": None, "layer": None, "m": 0}]
    m = 0
    for i, r in enumerate(inst["trace"]):
        if r["verdict"] == "violation":
            m += 1
        steps.append({"k": i + 1, "shape": r["id"], "verdict": r["verdict"], "thin": r["thin"],
                      "limit": r["limit"], "layer": r["layer"], "m": m})
    return steps


def replay_label(W: dict, steps: list[dict], k: int) -> str:
    """The replay stepper label the tool renders for step k (mirrors replayPanel)."""
    R = W["replay"]
    n = len(steps) - 1
    st = steps[k]
    if st["k"] == 0:
        return fill(R["step0"], n=n)
    if st["verdict"] == "violation":
        what = fill(R["whatViolation"], thin=st["thin"], limit=st["limit"])
    elif st["verdict"] == "pass":
        what = fill(R["whatPass"], thin=st["thin"], limit=st["limit"])
    else:
        what = fill(R["whatSkipped"], layer=st["layer"])
    return fill(R["step"], k=st["k"], n=n, id=st["shape"], what=what, m=st["m"])


def trace_rows(inst: dict, W: dict) -> list[list[str]]:
    """The trace table rows the tool renders for this instance (mirrors tracePanel)."""
    T = W["trace"]
    return [[r["id"], r["layer"], str(r["w"]), str(r["h"]), str(r["thin"]),
             str(r["limit"]) if r["limit"] is not None else T["limitNone"],
             T["verdicts"][r["verdict"]]] for r in inst["trace"]]


def run_lang(browser, lang: str, base: str) -> None:
    prefix = LANG_PREFIX[lang]
    docs_lang = DOCS / prefix
    tool_dir = docs_lang / "tools" / TOOL
    model_path = tool_dir / f"{TOOL}-lab-model.js"
    strings_path = tool_dir / f"{TOOL}-strings.js"
    tool_js_path = tool_dir / f"{TOOL}.js"
    chrome_path = docs_lang / "assets" / "clustering-ui.js"
    url = f"{base}/{prefix}tools/{TOOL}/index.html"
    tag = f"[{lang}]"

    meta = lab_meta(model_path, strings_path)
    CHALLENGES = meta["ids"]
    LEVELS = meta["levels"]
    CH_INST = meta["challengeInstance"]
    INST = meta["instances"]
    S = meta["strings"]                     # STRINGS[DEFAULT_LANG] of the built module
    BTN = S["buttons"]
    W = S["widgets"]
    ME = S["metrics"]
    CW = chrome_words(chrome_path)
    LEVEL_WORDS = level_words(model_path)
    MK_TPL, MK_SEP = marker_format(tool_js_path)

    record(f"{tag} page: built strings module DEFAULT_LANG is {lang!r}",
           meta["lang"] == lang, f"DEFAULT_LANG={meta['lang']!r}")
    record(f"{tag} page: model level words match the regex scan of the built model",
           sorted(set(LEVELS.values())) == sorted(LEVEL_WORDS), f"levels={LEVEL_WORDS}")

    pg = browser.new_page(viewport=VIEWPORT)
    errors: list[str] = []
    snapshots: list[str] = []

    def on_console(m) -> None:
        if m.type == "error":
            errors.append(f"console: {m.text}")

    def on_request(r) -> None:
        u = r.url
        if u == base or u.startswith(base + "/") or u.startswith(("data:", "blob:")) \
                or u.endswith("/favicon.ico"):
            return
        errors.append(f"request outside base: {u}")

    def on_response(r) -> None:
        if r.status >= 400 and not r.url.endswith("/favicon.ico"):
            errors.append(f"HTTP {r.status}: {r.url}")

    pg.on("console", on_console)
    pg.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    pg.on("requestfailed", lambda r: errors.append(f"requestfailed: {r.url}"))
    pg.on("request", on_request)
    pg.on("response", on_response)

    def snap() -> None:
        snapshots.append(pg.evaluate("() => document.body.textContent"))

    pg.goto(url, wait_until="load")
    pg.add_style_tag(content="html{scroll-behavior:auto!important}")
    pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)
    snap()

    # ---------- helpers (same structure as the clone test) ----------
    def status_info() -> dict:
        return pg.evaluate("() => { const e = document.querySelector('#lab-status');"
                           " return { cls: e.className, text: e.textContent }; }")

    def start(cid: str) -> None:
        pg.select_option("#lab-chal-sel", cid)
        pg.click("#lab-chal-start")

    def check() -> dict:
        pg.click("#lab-chal-check")
        return status_info()

    def state() -> dict:
        return pg.evaluate("() => window.__lab.state()")

    def btn(text: str):
        return pg.locator(f'button:text-is("{text}")')

    def measure(*ids: str) -> None:
        for i in ids:
            btn(i).click()

    def text_of(sel: str):
        return pg.evaluate("(sel) => { const e = document.querySelector(sel);"
                           " return e ? e.textContent : null; }", sel)

    def click_chip(cx: float, cy: float) -> None:
        pt = pg.evaluate(
            """([cx, cy]) => {
                const c = document.querySelector('#lab-root canvas');
                c.scrollIntoView({ block: "center", inline: "center" });
                const r = c.getBoundingClientRect();
                const st = window.__lab.state();
                const p = window.__lab.model.chipToCanvas(st.chip, cx, cy, c.clientWidth, c.clientHeight);
                return { px: p.px, py: p.py, x: r.left + p.px, y: r.top + p.py,
                         w: c.clientWidth, h: c.clientHeight };
            }""",
            [cx, cy],
        )
        assert 0 <= pt["px"] <= pt["w"] and 0 <= pt["py"] <= pt["h"], f"click outside canvas: {pt}"
        pg.mouse.click(pt["x"], pt["y"])

    def set_slider(v: int) -> None:
        pg.evaluate(
            """(v) => { const s = document.getElementById('limit-slider');
                       s.value = v; s.dispatchEvent(new Event('input')); }""",
            v,
        )
        pg.wait_for_timeout(150)

    def is_pass(info: dict) -> bool:
        return "pass" in info["cls"].split() and info["text"] == CW["passWord"]

    def is_fail(info: dict) -> bool:
        return "fail" in info["cls"].split() and info["text"] == CW["failWord"]

    def show(info: dict) -> str:
        return f'cls="{info["cls"]}" text="{info["text"]}"'

    # ---------- 0. page structure and the derived chrome labels ----------
    record(f"{tag} page: html lang attribute == {lang!r}",
           pg.get_attribute("html", "lang") == lang, pg.get_attribute("html", "lang"))
    handle = pg.evaluate("() => { const l = window.__lab; return [typeof l.state, typeof l.model,"
                         " typeof l.strings, typeof l.ui]; }")
    record(f"{tag} page: window.__lab exposes state()/model/strings/ui",
           handle == ["function", "object", "object", "object"], str(handle))
    nav_langs = pg.evaluate("() => [...document.querySelectorAll('nav.langs a[data-lang]')]"
                            ".map(a => a.dataset.lang)")
    record(f"{tag} page: injected header nav.langs carries en/fr/zh links",
           nav_langs == ["en", "fr", "zh"], str(nav_langs))
    info = status_info()
    record(f"{tag} page: status on load is the derived idle word",
           "idle" in info["cls"].split() and info["text"] == CW["idleWord"], show(info))
    opts = pg.eval_on_selector_all("#lab-chal-sel option", "els => els.map(e => e.value)")
    record(f"{tag} page: the model challenges are listed in #lab-chal-sel",
           opts == CHALLENGES, f"options={opts}")
    opt_texts = pg.eval_on_selector_all("#lab-chal-sel option", "els => els.map(e => e.textContent)")
    want_texts = [f"[{LEVELS[c]}] {S['challenges'][c]['title']}" for c in CHALLENGES]
    record(f"{tag} page: menu options show the derived level word + challenge title",
           opt_texts == want_texts, f"got={opt_texts[:2]}")
    record(f"{tag} page: picker label is the derived one",
           text_of('label[for="lab-chal-sel"]') == CW["pickOne"], text_of('label[for="lab-chal-sel"]'))
    record(f"{tag} page: Start button label (challenge off) is derived",
           text_of("#lab-chal-start") == CW["startLabel"], text_of("#lab-chal-start"))
    record(f"{tag} page: Check button label is derived",
           text_of("#lab-chal-check") == CW["checkBtn"], text_of("#lab-chal-check"))
    record(f"{tag} page: hint button label (hint hidden) is derived",
           text_of("#lab-chal-hint") == CW["hintShow"], text_of("#lab-chal-hint"))
    record(f"{tag} page: Next button label is derived",
           text_of("#lab-chal-next") == CW["nextBtn"], text_of("#lab-chal-next"))
    record(f"{tag} page: Stop button label is derived",
           text_of("#lab-chal-stop") == CW["stopBtn"], text_of("#lab-chal-stop"))
    progress = text_of(".chal-progress")
    record(f"{tag} page: progress line uses the derived cleared word",
           progress == f"0 / {len(CHALLENGES)} {CW['clearedWord']}", progress)
    starter_label = text_of("#lab-starter")
    record(f"{tag} page: starter button renders S.starterButton, not the chrome fallback",
           starter_label == S["starterButton"],
           f"rendered={starter_label!r} fallback={CW['starterFallback']!r}")
    h2s = pg.evaluate("() => [...document.querySelectorAll('#lab-root .tool-layout > .panel')]"
                      ".map(p => { const h = p.querySelector('h2'); return h ? h.textContent : null; })")
    record(f"{tag} page: canvas + metrics panel headings are the derived ones",
           h2s == CW["panelH2s"], f"got={h2s} want={CW['panelH2s']}")
    note = pg.inner_text(".starter-note")
    record(f"{tag} page: gates(a) intro bridge from Lab 03 renders in the starter note",
           S["introBridge"] in note and "Lab 03" in note, note[:120].replace("\n", " "))
    record(f"{tag} page: gates(c) handoff hook to Lab 05 renders in the starter note",
           S["handoffHook"] in note and "Lab 05" in note, note[-120:].replace("\n", " "))
    record(f"{tag} page: gates(b) one-sentence Lab 03 marker-schema reference renders",
           S["markerRef"] in note, "checked")
    first = CHALLENGES[0]
    start(first)
    info = status_info()
    record(f"{tag} page: Start shows the derived armed word",
           "idle" in info["cls"].split() and info["text"] == CW["armedWord"], show(info))
    snap()
    record(f"{tag} page: Start button flips to the derived Restart label",
           text_of("#lab-chal-start") == CW["restartLabel"], text_of("#lab-chal-start"))
    record(f"{tag} page: the challenge prompt renders the built strings prompt",
           S["challenges"][first]["prompt"] in pg.inner_text(".chal-prompt"), "checked")
    pg.click("#lab-chal-hint")
    record(f"{tag} page: hint button flips to the derived Hide label",
           text_of("#lab-chal-hint") == CW["hintHide"], text_of("#lab-chal-hint"))
    strong = pg.evaluate("() => { const e = document.querySelector('.chal-hint strong');"
                         " return e ? e.textContent : null; }")
    record(f"{tag} page: hint paragraph shows the derived strong word + the built hint",
           strong == CW["hintStrong"] and S["challenges"][first]["hint"] in pg.inner_text(".chal-hint"),
           f"strong={strong!r}")
    snap()
    pg.click("#lab-chal-hint")  # hide again

    # ---------- 1. per challenge: 0 pass on load / Start / Reset / reveal / reveal+edit ----------
    for cid in CHALLENGES:
        # (a) load: the starter preset + a picked-but-not-started challenge never passes
        pg.click("#lab-starter")
        pg.select_option("#lab-chal-sel", cid)
        snap()
        info = status_info()
        st = state()
        ok = ("pass" not in info["cls"].split() and info["text"] != CW["passWord"]
              and st["acted"] is False and st["markers"] == []
              and (CW["starterWord"] is None or info["text"] == CW["starterWord"]))
        record(f"{tag} negative:load-no-pass:{cid}", ok, f"{show(info)} acted={st['acted']}")
        # (b) Start (preset): Check on the empty marker list fails and never throws (Gate 0 regression)
        start(cid)
        info = check()
        record(f"{tag} negative:start-no-pass:{cid}", is_fail(info), show(info))
        # (c) mid-challenge Reset-to-starter preset
        start(cid)
        btn(BTN["reset"]).click()
        info = check()
        record(f"{tag} negative:preset-no-pass:{cid}", is_fail(info), show(info))
        # (d) study reveal
        start(cid)
        btn(BTN["reveal"]).click()
        st = state()
        info = check()
        record(f"{tag} negative:reveal-no-pass:{cid}",
               is_fail(info) and st["revealed"] is True,
               f"{show(info)} revealed={st['revealed']}")
        # (e) reveal + one edit (the first shape of the challenge's own instance)
        start(cid)
        btn(BTN["reveal"]).click()
        btn(INST[CH_INST[cid]]["shapes"][0]["id"]).click()
        st = state()
        info = check()
        record(f"{tag} negative:reveal-plus-edit-no-pass:{cid}",
               is_fail(info) and st["revealed"] is True and st["dirty"] is True,
               f"{show(info)} revealed={st['revealed']} dirty={st['dirty']}")
    snap()

    # ---------- 2. metrics: the study reveal shows the golden line (derived) ----------
    cid = "record-d"
    start(cid)
    btn(BTN["reveal"]).click()
    mtext = pg.inner_text(".metrics-body")
    inst = INST[CH_INST[cid]]
    golden_txt = marker_list_text(inst["golden"], MK_TPL, MK_SEP) if inst["golden"] else ME["markersNone"]
    record(f"{tag} metrics: reveal shows the golden line (study only)",
           fill(ME["goldenLine"], list=golden_txt) in mtext, mtext.replace("\n", " | ")[:200])
    snap()

    # ---------- 3. positives (the learner's own measures / records -> pass class + pass word) ----------
    cid = "measure-d"
    start(cid)
    d = next(s for s in INST[CH_INST[cid]]["shapes"] if s["id"] == "D")
    click_chip((d["x0"] + d["x1"]) / 2, (d["y0"] + d["y1"]) / 2)  # REAL canvas click via chipToCanvas
    info = check()
    record(f"{tag} positive:measure-d (canvas click)", is_pass(info), show(info))
    snap()

    cid = "measure-b-equality"
    start(cid)
    measure("B")
    info = check()
    record(f"{tag} positive:measure-b-equality", is_pass(info), show(info))
    tr = next(r for r in INST[CH_INST[cid]]["trace"] if r["id"] == "B")
    mtext = pg.inner_text(".metrics-body")
    record(f"{tag} metrics:measure-b-equality shows the derived pass line",
           fill(ME["measurement"]["pass"], id="B", layer=tr["layer"], w=tr["w"], h=tr["h"],
                thin=tr["thin"], limit=tr["limit"]) in mtext,
           mtext.replace("\n", " | ")[:200])

    cid = "record-d"
    start(cid)
    measure("D")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:record-d", is_pass(info), show(info))
    tr = next(r for r in INST[CH_INST[cid]]["trace"] if r["id"] == "D")
    marker = {"shapes": ["D"], "value": tr["thin"], "limit": tr["limit"]}
    mtext = pg.inner_text(".metrics-body")
    record(f"{tag} metrics:record-d shows the derived recorded-markers line",
           fill(ME["markers"], n=1, list=marker_list_text([marker], MK_TPL, MK_SEP)) in mtext,
           mtext.replace("\n", " | ")[:200])

    start("golden-all-shapes")
    measure("A", "B", "D")
    btn(BTN["record"]).click()
    measure("C", "V")
    info = check()
    record(f"{tag} positive:golden-all-shapes", is_pass(info), show(info))

    start("equal-limit")
    measure("E", "F")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:equal-limit", is_pass(info), show(info))

    cid = "area-pitfall"
    start(cid)
    measure("G")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:area-pitfall", is_pass(info), show(info))
    tr = next(r for r in INST[CH_INST[cid]]["trace"] if r["id"] == "G")
    mtext = pg.inner_text(".metrics-body")
    record(f"{tag} metrics:area-pitfall shows the derived violation line (thin, not the area)",
           fill(ME["measurement"]["violation"], id="G", layer=tr["layer"], w=tr["w"], h=tr["h"],
                thin=tr["thin"], limit=tr["limit"]) in mtext,
           mtext.replace("\n", " | ")[:200])

    start("per-layer")
    measure("P", "Q")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:per-layer", is_pass(info), show(info))

    start("no-rule-skip")
    measure("R", "S")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:no-rule-skip", is_pass(info), show(info))

    start("input-order")
    measure("Z")
    btn(BTN["record"]).click()
    measure("Y")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:input-order", is_pass(info), show(info))

    start("limit-flip")
    measure("A")
    btn(BTN["record"]).click()
    measure("B")
    btn(BTN["record"]).click()
    measure("D")
    btn(BTN["record"]).click()
    info = check()
    record(f"{tag} positive:limit-flip", is_pass(info), show(info))
    snap()

    # ---------- 4. specific negatives (fail class + fail word) ----------
    start("measure-d")
    measure("A")
    info = check()
    record(f"{tag} negative:wrong-shape:measure-d", is_fail(info), show(info))

    start("measure-b-equality")
    measure("D")
    info = check()
    record(f"{tag} negative:violation-not-pass:measure-b-equality", is_fail(info), show(info))

    start("record-d")
    measure("D")  # measured but not recorded
    info = check()
    record(f"{tag} negative:no-record:record-d", is_fail(info), show(info))

    start("record-d")
    btn(BTN["record"]).click()  # record with no measurement
    info = check()
    record(f"{tag} negative:record-without-measure:record-d", is_fail(info), show(info))

    start("golden-all-shapes")
    measure("A", "B", "D")
    btn(BTN["record"]).click()  # only three shapes measured
    info = check()
    record(f"{tag} negative:partial-sweep:golden-all-shapes", is_fail(info), show(info))

    start("equal-limit")
    measure("E", "F")  # measured but not recorded
    info = check()
    record(f"{tag} negative:no-record:equal-limit", is_fail(info), show(info))

    start("area-pitfall")
    measure("G")  # measured but not recorded
    info = check()
    record(f"{tag} negative:no-record:area-pitfall", is_fail(info), show(info))

    start("per-layer")
    measure("P")
    btn(BTN["record"]).click()  # P passes: record refused
    measure("Q")  # Q measured but not recorded
    info = check()
    record(f"{tag} negative:record-refused-on-pass:per-layer", is_fail(info), show(info))

    start("no-rule-skip")
    measure("R", "S")  # measured but not recorded
    info = check()
    record(f"{tag} negative:no-record:no-rule-skip", is_fail(info), show(info))

    start("input-order")
    measure("Y")
    btn(BTN["record"]).click()
    measure("Z")
    btn(BTN["record"]).click()  # reversed order
    info = check()
    record(f"{tag} negative:reversed-order:input-order", is_fail(info), show(info))

    start("limit-flip")
    measure("A")
    btn(BTN["record"]).click()
    measure("B")
    btn(BTN["record"]).click()  # D missing
    info = check()
    record(f"{tag} negative:missing-record:limit-flip", is_fail(info), show(info))

    # double record is refused (no duplicate markers)
    start("record-d")
    measure("D")
    btn(BTN["record"]).click()
    btn(BTN["record"]).click()
    st = state()
    info = check()
    record(f"{tag} negative:record-twice-refused: exactly one marker kept",
           len(st["markers"]) == 1 and is_pass(info), f"markers={st['markers']} {show(info)}")

    # ---------- 5. metrics panel lines on a fresh board (all derived from S.metrics.*) ----------
    cid = "record-d"
    start(cid)
    inst = INST[CH_INST[cid]]
    chip = inst["chip"]
    layer = inst["sliderLayer"]
    mtext = pg.inner_text(".metrics-body")
    expected_lines = [
        fill(ME["instance"], name=S["instances"][CH_INST[cid]], chipW=chip["x1"] - chip["x0"],
             chipH=chip["y1"] - chip["y0"], n=len(inst["shapes"]), layer=layer,
             limit=inst["minWidth"][layer]),
        ME["measurement"]["none"],
        ME["markersNone"],
        fill(ME["view"], view=S["view"]["yours"]),
        fill(ME["acted"], acted=ME["actedNo"]),
        ME["zoneNote"],
        ME["tip"],
    ]
    for i, line in enumerate(expected_lines, 1):
        record(f"{tag} metrics: panel line {i} renders the derived string", line in mtext, line[:140])

    # ---------- 6. the five pedagogy widgets, with their derived labels ----------
    start("record-d")  # clean canonical board
    inst = INST[CH_INST["record-d"]]
    layer = inst["sliderLayer"]
    rule = inst["minWidth"][layer]

    def badge_expect(scan: dict, badge: str) -> bool:
        """The badge must name every flip (derived strings) and declare the derived pass count."""
        L = W["limit"]
        if scan["flips"]:
            names = all(fill(L["flipToPass"] if f["atRule"] else L["flipToViolation"],
                             id=f["id"], thin=f["thin"], rule=scan["rule"], slider=scan["slider"])
                        in badge for f in scan["flips"])
            tail = fill(L["badgeFlip"].split("{flips}")[1], slider=scan["slider"], nPass=scan["nPass"],
                        n=scan["n"], layer=scan["layer"]).strip()
            return names and tail in badge
        return fill(L["badgeSame"], rule=scan["rule"], slider=scan["slider"], nPass=scan["nPass"],
                    n=scan["n"], layer=scan["layer"]) in badge

    # --- 6a. min_width trade-off slider + live flip badge ---
    record(f"{tag} widgets: limit panel title is derived",
           text_of("#lab-limit h2") == fill(W["limit"]["title"], layer=layer), text_of("#lab-limit h2"))
    record(f"{tag} widgets: slider label is derived",
           text_of('label[for="limit-slider"]') == W["limit"]["slider"],
           text_of('label[for="limit-slider"]'))
    record(f"{tag} widgets: quick button label is derived",
           text_of("#limit-quick") == fill(W["limit"]["quick"], rule=rule), text_of("#limit-quick"))
    record(f"{tag} widgets: slider defaults to the rule limit",
           text_of("#limit-val") == fill(W["limit"]["value"], layer=layer, slider=rule),
           text_of("#limit-val"))
    scan = limit_scan(inst, rule)
    list_rule = marker_list_text(scan["markers"], MK_TPL, MK_SEP) if scan["markers"] else W["limit"]["listNone"]
    record(f"{tag} widgets: rule line renders the derived string",
           text_of("#limit-rule-line") == fill(W["limit"]["ruleLine"], rule=rule,
                                               count=len(scan["markers"]), layer=layer, list=list_rule),
           text_of("#limit-rule-line"))
    high = rule + 2
    set_slider(high)
    scan = limit_scan(inst, high)
    badge = text_of("#limit-badge")
    record(f"{tag} widgets: slider {high} -> badge names the flips and the pass count (derived)",
           badge_expect(scan, badge), badge)
    list_slider = marker_list_text(scan["markers"], MK_TPL, MK_SEP) if scan["markers"] else W["limit"]["listNone"]
    record(f"{tag} widgets: slider {high} -> slider line renders the derived string",
           text_of("#limit-slider-line") == fill(W["limit"]["sliderLine"], slider=high,
                                                 count=len(scan["markers"]), layer=layer,
                                                 list=list_slider),
           text_of("#limit-slider-line"))
    low = max(1, rule - 2)
    set_slider(low)
    scan = limit_scan(inst, low)
    badge = text_of("#limit-badge")
    record(f"{tag} widgets: slider {low} -> badge names the flips and the pass count (derived)",
           badge_expect(scan, badge), badge)
    pg.click("#limit-quick")
    pg.wait_for_timeout(150)
    scan = limit_scan(inst, rule)
    badge = text_of("#limit-badge")
    record(f"{tag} widgets: quick button restores the rule limit (derived no-flips badge)",
           badge_expect(scan, badge), badge)

    # --- 6b. per-shape trace table ---
    pg.click("#lab-trace summary")
    record(f"{tag} widgets: trace panel title is derived",
           text_of("#lab-trace summary") == W["trace"]["title"], text_of("#lab-trace summary"))
    rows_t = pg.evaluate(
        """() => [...document.querySelectorAll('#trace-table tbody tr')].map(
               r => [...r.querySelectorAll('td')].map(td => td.textContent.trim()))""")
    record(f"{tag} widgets: trace table lists every shape in input order with derived verdicts",
           rows_t == trace_rows(inst, W), str(rows_t))
    start("no-rule-skip")
    pg.click("#lab-trace summary")
    rows_t = pg.evaluate(
        """() => [...document.querySelectorAll('#trace-table tbody tr')].map(
               r => [...r.querySelectorAll('td')].map(td => td.textContent.trim()))""")
    record(f"{tag} widgets: trace table on the no-rule instance shows the derived skipped row",
           rows_t == trace_rows(INST[CH_INST["no-rule-skip"]], W), str(rows_t))
    start("record-d")

    # --- 6c. match replay stepper ---
    steps = replay_steps(inst)
    record(f"{tag} widgets: replay panel title is derived",
           text_of("#lab-replay h2") == W["replay"]["title"], text_of("#lab-replay h2"))
    record(f"{tag} widgets: replay Prev/Next/Play labels are derived",
           text_of("#replay-prev") == W["replay"]["prev"]
           and text_of("#replay-next") == W["replay"]["next"]
           and text_of("#replay-play") == W["replay"]["play"],
           f"{text_of('#replay-prev')!r} {text_of('#replay-next')!r} {text_of('#replay-play')!r}")
    label0 = text_of("#replay-label")
    record(f"{tag} widgets: replay starts at step 0 (derived label)",
           label0 == replay_label(W, steps, 0), label0)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    record(f"{tag} widgets: replay step 1 processes the first shape (derived label)",
           pg.evaluate("window.__lab.ui.replayStep") == 1
           and text_of("#replay-label") == replay_label(W, steps, 1), text_of("#replay-label"))
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    record(f"{tag} widgets: replay step 3 processes the third shape (derived label)",
           pg.evaluate("window.__lab.ui.replayStep") == 3
           and text_of("#replay-label") == replay_label(W, steps, 3), text_of("#replay-label"))
    pg.click("#replay-prev")
    pg.wait_for_timeout(120)
    record(f"{tag} widgets: replay Prev returns to step 2",
           pg.evaluate("window.__lab.ui.replayStep") == 2, text_of("#replay-label"))

    # --- 6d. live rule checklist ---
    start("golden-all-shapes")  # fresh canonical board, no measurement
    record(f"{tag} widgets: rules panel title is derived",
           text_of("#lab-rules h2") == W["rules"]["title"], text_of("#lab-rules h2"))
    record(f"{tag} widgets: checklist idle before any measure",
           text_of("#rule-idle") == W["rules"]["idle"], text_of("#rule-idle"))
    stages = list(W["rules"]["badges"])  # RULE, THIN, LIMIT — the badge order of the tool
    measure("D")
    classes = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.className)")
    texts = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.textContent)")
    record(f"{tag} widgets: checklist on D (violation): every stage holds (derived badge words)",
           len(classes) == len(stages) and all("ok" in c for c in classes)
           and all(W["rules"]["badges"][k] in t and W["rules"]["ok"] in t
                   for k, t in zip(stages, texts)),
           str(classes))
    measure("B")
    classes = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.className)")
    texts = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.textContent)")
    record(f"{tag} widgets: checklist on B (equality pass): the last stage fails, the rest hold",
           len(classes) == len(stages) and "bad" in classes[-1]
           and all("ok" in c for c in classes[:-1]) and W["rules"]["bad"] in texts[-1],
           str(classes))
    start("no-rule-skip")
    measure("R")
    classes = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.className)")
    texts = pg.evaluate("() => [...document.querySelectorAll('#rule-bar .rule')].map(e => e.textContent)")
    record(f"{tag} widgets: checklist on R (no-rule layer): the first stage fails",
           len(classes) == len(stages) and "bad" in classes[0] and W["rules"]["bad"] in texts[0],
           str(classes))

    # --- 6e. forbidden zones (pixel-sampled on the canvas) ---
    def sample_region(x0, y0, x1, y1, plain_rgb):
        return pg.evaluate(
            """([x0, y0, x1, y1, plain]) => {
                const c = document.querySelector('#lab-root canvas');
                const r = c.getBoundingClientRect();
                const dpr = c.width / r.width;
                const st = window.__lab.state();
                const M = window.__lab.model;
                const a = M.chipToCanvas(st.chip, x0, y1, c.clientWidth, c.clientHeight);
                const b = M.chipToCanvas(st.chip, x1, y0, c.clientWidth, c.clientHeight);
                const g = c.getContext('2d');
                let n = 0, marked = 0;
                for (let x = Math.ceil(a.px * dpr) + 2; x < b.px * dpr - 2; x += 2)
                  for (let y = Math.ceil(a.py * dpr) + 2; y < b.py * dpr - 2; y += 2) {
                    const d = g.getImageData(x, y, 1, 1).data; n++;
                    if (Math.abs(d[0]-plain[0]) + Math.abs(d[1]-plain[1]) + Math.abs(d[2]-plain[2]) > 60) marked++;
                  }
                return { n, marked };
            }""",
            [x0, y0, x1, y1, plain_rgb],
        )

    BG = (247, 245, 240)  # the core's canvas background #f7f5f0
    M1_PLAIN = tuple(round(0.35 * c + 0.65 * b) for c, b in zip((42, 111, 151), BG))  # #2a6f97 at 0.35
    M3_PLAIN = tuple(round(0.35 * c + 0.65 * b) for c, b in zip((85, 85, 85), BG))    # #555 fallback at 0.35

    start("record-d")  # canonical
    z1 = sample_region(19.3, 2.3, 20.7, 4.7, BG)  # inside D's shortfall strip (needs 3x3, is 1 wide)
    record(f"{tag} widgets: D's shortfall zone is hatched (forbidden zone)",
           z1["n"] > 40 and z1["marked"] > z1["n"] * 0.08, str(z1))
    z2 = sample_region(2.6, 2.6, 4.4, 4.4, M1_PLAIN)  # inside A, away from its dashed square edges
    record(f"{tag} widgets: A's interior is NOT hatched (A covers its 3x3 square)",
           z2["n"] > 20 and z2["marked"] < z2["n"] * 0.05, str(z2))

    start("no-rule-skip")  # norule instance
    z3 = sample_region(0.2, 0.15, 0.8, 0.55, M3_PLAIN)  # inside R (M3, no rule)
    record(f"{tag} widgets: R (layer without a rule) is hatched as skipped",
           z3["n"] > 20 and z3["marked"] > z3["n"] * 0.08, str(z3))

    start("per-layer")  # perlayer instance
    z4 = sample_region(14.2, 0.3, 14.8, 4.7, BG)  # inside Q's right shortfall strip
    record(f"{tag} widgets: Q's right shortfall strip is hatched (M2 limit 5, Q is 4 wide)",
           z4["n"] > 40 and z4["marked"] > z4["n"] * 0.08, str(z4))
    z5 = sample_region(10.5, 4.2, 13.5, 4.8, BG)  # inside Q's top shortfall strip
    record(f"{tag} widgets: Q's top shortfall strip is hatched (Q is 4 tall)",
           z5["n"] > 40 and z5["marked"] > z5["n"] * 0.08, str(z5))
    z6 = sample_region(1.2, 1.2, 1.8, 1.8, M1_PLAIN)  # inside P (M1 limit 3, P is 4x4)
    record(f"{tag} widgets: P's interior is NOT hatched (P passes M1's own limit 3)",
           z6["n"] > 20 and z6["marked"] < z6["n"] * 0.05, str(z6))

    # --- 6f. widget purity: operating every widget never touches the challenge state ---
    start("record-d")
    st_before = state()
    set_slider(high)
    pg.click("#replay-next")
    pg.wait_for_timeout(120)
    pg.click("#lab-trace summary")
    pick_nothing = state()
    record(f"{tag} widgets: operating slider/stepper/table leaves the state byte-identical",
           json.dumps(pick_nothing, sort_keys=True) == json.dumps(st_before, sort_keys=True),
           f"changed={pick_nothing != st_before}")
    info = check()
    st_after = state()
    record(f"{tag} widgets: widget operations do not count as learner actions (Check fails, acted=false)",
           is_fail(info) and st_after["acted"] is False, f"{show(info)} acted={st_after['acted']}")

    # replay auto-play button exists and advances (timer self-clears at the end)
    pg.click("#replay-play")
    pg.wait_for_timeout(1000)
    stepped = pg.evaluate("window.__lab.ui.replayStep")
    record(f"{tag} widgets: replay Play auto-advances the stepper", stepped >= 1, f"replayStep={stepped}")
    pg.wait_for_timeout(3600)  # let the timer run to the end and self-clear
    snap()

    # ---------- 7. the page's words, in this language ----------
    body_all = "\n".join(snapshots)
    if lang == "en":
        missing = [w for w in LEFTOVER_EN if w != "Load starter example" and w not in body_all]
        record(f"{tag} i18n: the English chrome words are present (the leftover list is non-vacuous)",
               not missing, f"missing={missing}")
    else:
        left = [w for w in LEFTOVER_EN if w in body_all]
        record(f"{tag} i18n: no English leftover phrase in the lab body text", not left, f"left={left}")
        if lang == "fr":
            record(f"{tag} i18n: the built FR starter button label appears in the body",
                   S["starterButton"] in body_all, S["starterButton"])
        if lang == "zh":
            cjk_body = bool(re.search(r"[\u4e00-\u9fff]", body_all))
            cjk_lab = bool(re.search(r"[\u4e00-\u9fff]",
                                     pg.evaluate("() => document.getElementById('lab-root').textContent")))
            record(f"{tag} i18n: the body (and the lab root) contain CJK text",
                   cjk_body and cjk_lab, f"body={cjk_body} lab-root={cjk_lab}")

    # ---------- 8. no console / page / request / HTTP errors ----------
    record(f"{tag} page: no console error, pageerror, failed request, HTTP >= 400"
           " or request outside the base",
           not errors, "; ".join(errors[:5]))
    pg.close()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="http://127.0.0.1:8090",
                    help="base URL of the already-served built site")
    ap.add_argument("--lang", choices=["en", "fr", "zh", "all"], default="all")
    ap.add_argument("--headed", action="store_true")
    args = ap.parse_args()
    base = args.base.rstrip("/")
    langs = ["en", "fr", "zh"] if args.lang == "all" else [args.lang]

    missing = []
    for lang in langs:
        tool_dir = DOCS / LANG_PREFIX[lang] / "tools" / TOOL
        for name in ("index.html", f"{TOOL}.js", f"{TOOL}-lab-model.js", f"{TOOL}-strings.js"):
            if not (tool_dir / name).is_file():
                missing.append(str(tool_dir / name))
        chrome = DOCS / LANG_PREFIX[lang] / "assets" / "clustering-ui.js"
        if not chrome.is_file():
            missing.append(str(chrome))
    if missing:
        print("FAIL built site not found — build it first "
              "(python3 build_site.py --repo <eda-learning clone>), then serve it from this repo's root:")
        print("  /home/capeur/eda-venv/bin/python "
              "/home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090")
        for p in missing:
            print(f"  missing: {p}")
        return 1

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not args.headed)
        try:
            for lang in langs:
                try:
                    run_lang(browser, lang, base)
                except Exception as exc:  # one language must not kill the others
                    record(f"[{lang}] run: completed without exception", False,
                           f"{type(exc).__name__}: {str(exc)[:300]}")
        finally:
            browser.close()

    nfail = sum(1 for _, ok in results if not ok)
    print(f"\n{len(results)} checks, {nfail} failed")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
