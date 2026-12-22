#!/usr/bin/env python3
"""Build the trilingual (English / French / Chinese) Lab 04 GitHub Pages site (single-layer region, width) into docs/.

    docs/            English page + English lab
    docs/fr/         French page + French lab
    docs/zh/         Chinese page + Chinese lab
    Every shell carries the EN | FR | 中文 switcher (it rewrites the URL language segment and keeps the
    Light/Dark theme, persisted in localStorage["site-theme"] and synced live into the lesson player,
    the lesson pages and the lab via the "storage" event).

This is a lessons-only site: there is no slide video, no video parts, no subtitles file, no slide deck. The media are
the animated lessons of the lesson-animator (docs/lessons/, docs/fr/lessons/, docs/zh/lessons/, one player with all
five parts per language), built by that skill, not here. They survive a rebuild, and the page shows the player (an
iframe) only when docs/<lang>/lessons/index.html exists, so the site builds before the first lesson is made.

Sources
    English: your eda-learning clone (with the Lab 04 upgrade applied)
        courses/learn_pattern_matching/module01-05-single-layer-region/   transcript, EXAMPLES.md, quiz.json, examples/
        platform/tools/single-layer-region/                                 interactive browser lab (tests/ is not copied)
    French: this repo
        i18n/fr/module01-05-single-layer-region/transcript.md               French narration (same sentences as the English one)
        i18n/fr/EXAMPLES.md, quiz.json                                     Track A guide and quiz
        i18n/fr/single-layer-region-strings.js                             French copy of the lab's strings module (same shape, checked)
        i18n/fr/lab_strings.py                                             French text for the lab page and the shared challenge chrome
    Chinese: this repo
        i18n/zh/module01-05-single-layer-region/transcript.md               Chinese narration (subtitles; native-reader check pending)
        i18n/zh/EXAMPLES.md, quiz.json                                     Track A guide and quiz
        i18n/zh/single-layer-region-strings.js                             Chinese copy of the lab's strings module (same shape, checked)
        i18n/zh/lab_strings.py                                             Chinese text for the lab page and the shared challenge chrome
        i18n/strings.py                                                    page text in all three languages
        site_src/img/lab-en.png, lab-fr.png, lab-zh.png                    the lab screenshot (tools/capture_lab.py)

The EN, FR and ZH transcripts must have the same number of sentences in every slide: tools/check_sentences.py runs
first and stops the build when they differ.

Usage (from this repo's root):
    python3 build_site.py --repo ../eda-learning-lab04

Needs: python3, node (to check the French and Chinese strings modules), and `pip install markdown pillow`.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "site_src"
I18N = HERE / "i18n"
FR_ROOT = I18N / "fr"
ZH_ROOT = I18N / "zh"
MODULE = "module01-05-single-layer-region"
FR_MODULE = FR_ROOT / MODULE
ZH_MODULE = ZH_ROOT / MODULE
MODULE_REL = Path("courses/learn_pattern_matching") / MODULE
TOOL_REL = Path("platform/tools/single-layer-region")
TOOL = "single-layer-region"
STRINGS_JS = "single-layer-region-strings.js"   # every word of the lab; docs/<lang>/ gets i18n/<lang>/<same name>
ASSET_REL = Path("platform/assets")

# The five lessons, as (first slide, last slide) of transcript.md (slides = narration sections; no PDF in this lab).
# Titles: i18n/strings.py (part_titles); the lessons themselves are in lessons/part-N/storyboard.json.
PARTS = [(1, 5), (6, 10), (11, 16), (17, 23), (24, 30)]

LANG_PREFIX = {"en": "", "fr": "fr/", "zh": "zh/"}   # URL language segment of each shell

sys.path.insert(0, str(I18N))
from strings import LANGS  # noqa: E402


FONTS = [  # self-hosted (fonts.googleapis.com is blocked or very slow in some regions)
    ("Source Sans 3", 400, "source-sans-3-latin-400-normal.woff2"),
    ("Source Sans 3", 600, "source-sans-3-latin-600-normal.woff2"),
    ("Source Sans 3", 700, "source-sans-3-latin-700-normal.woff2"),
    ("Fraunces", 500, "fraunces-latin-500-normal.woff2"),
    ("Fraunces", 700, "fraunces-latin-700-normal.woff2"),
    ("IBM Plex Mono", 400, "ibm-plex-mono-latin-400-normal.woff2"),
    ("IBM Plex Mono", 500, "ibm-plex-mono-latin-500-normal.woff2"),
]
GOOGLE_FONTS = re.compile(r'@import url\("https://fonts\.googleapis\.com[^)]*\);\s*')


def fontface_css(prefix: str) -> str:
    """@font-face rules pointing at docs/fonts/ (prefix = path from the CSS file)."""
    return "".join(
        f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:swap;'
        f'src:url("{prefix}{f}") format("woff2");}}\n'
        for fam, w, f in FONTS
    )


def webp(src: Path, dest: Path, width: int, quality: int = 82) -> None:
    """Resized WebP copy for fast page loads (the full PNG stays available)."""
    from PIL import Image

    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "WEBP", quality=quality, method=6)


def die(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- lessons (built by the lesson-animator)

def lessons_ready(out: Path) -> bool:
    """The player of the lessons (docs/<lang>/lessons/index.html) was built."""
    return (out / "lessons" / "index.html").is_file()


def lessons_html(t: dict, out: Path) -> tuple[str, str]:
    """(nav link, section) for the lesson player: both empty until the player exists. The section sits in a
    wide wrap (out of the narrow reading column) with a framed title block above the rounded player card."""
    if not lessons_ready(out):
        return "", ""
    nav = f'<a href="#lessons">{t["nav_lessons"]}</a>'
    section = (
        '<section id="lessons">\n'
        '    <div class="wrap wrap-wide">\n'
        '      <div class="card lessons-head">\n'
        f'        <h2>{t["lessons_h2"]}</h2>\n'
        f'        <p>{t["lessons_intro"]}</p>\n'
        '      </div>\n'
        '      <div class="card lessons-card">\n'
        f'        <iframe class="lesson-player" src="lessons/index.html" title="{esc(t["lessons_title"])}" allow="autoplay; fullscreen; screen-wake-lock" allowfullscreen '
        'style="width:100%;border:0;min-height:700px"></iframe>\n'
        '      </div>\n'
        '      <script>\n'
        'addEventListener("message", (e) => { const f = document.querySelector(".lesson-player");\n'
        '  if (f && e.source === f.contentWindow && e.data && e.data.lessonPlayer && e.data.ev === "height"\n'
        '      && !document.documentElement.classList.contains("pseudo-fs")\n'
        '      && !matchMedia("(orientation: landscape) and (max-height: 500px)").matches) f.style.height = e.data.h + 16 + "px"; });\n'
        '      </script>\n'
        '    </div>\n'
        '  </section>')
    return nav, section


# ---------------------------------------------------------------- language switcher (every shell)

def langs_nav(t: dict, cur: str, base: str, page: str) -> str:
    """The EN | FR | 中文 pill on a shell page. `base` is the path from the page to the docs root, `page` the
    path from the docs root to this page (e.g. "index.html" or "tools/single-layer-region/index.html").
    The hrefs are correct without JavaScript; the inline script rewrites the URL language segment on click
    (keeping query and hash) and marks the current language. The theme survives the switch because every
    page bootstraps <html data-theme> from localStorage["site-theme"]."""
    links = []
    for lang in ("en", "fr", "zh"):
        href = f"{base}{LANG_PREFIX[lang]}{page}"
        on = ' class="on"' if lang == cur else ""
        links.append(f'        <a href="{href}" data-lang="{lang}" hreflang="{lang}" lang="{lang}"{on}>{t["lang_" + lang]}</a>')
    root_base = base if base else "./"   # data-base must resolve to the docs root directory, not the page itself
    return (
        f'      <nav class="langs" aria-label="{esc(t["langs_label"])}" data-cur="{cur}" data-base="{root_base}">\n'
        + "\n".join(links)
        + "\n      </nav>"
    )


LANGS_SCRIPT = """<script>
    // EN | FR | 中文: rewrite the URL language segment of the current page (subpath-safe: the segment sits
    // right after the docs root given by data-base), keeping query and hash. The Light/Dark theme is kept
    // because it lives in localStorage["site-theme"] and every page reads it back on load.
    (function () {
      var nav = document.querySelector("nav.langs");
      if (!nav) return;
      var cur = nav.dataset.cur;
      nav.querySelectorAll("a[data-lang]").forEach(function (a) {
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var t = a.dataset.lang;
          var root = new URL(nav.dataset.base, location.href);
          var rest = location.pathname.slice(root.pathname.length);
          if (cur !== "en" && rest.indexOf(cur + "/") === 0) rest = rest.slice(cur.length + 1);
          location.href = root.pathname + (t === "en" ? "" : t + "/") + rest + location.search + location.hash;
        });
      });
    })();
  </script>"""


# ---------------------------------------------------------------- browser lab

def copy_lab(repo: Path, out: Path, t: dict, lang: str, base: str) -> None:
    """Copy the lab into docs/<lang>/ and give it a standalone header (brand, home, lessons, the EN | FR | 中文
    switcher), a footer, the page language and the Light/Dark theme bootstrap (localStorage["site-theme"],
    synced live via the "storage" event — the same key the site page and the lesson player read)."""
    tool, assets = repo / TOOL_REL, repo / ASSET_REL
    dest_tool, dest_assets = out / "tools" / TOOL, out / "assets"
    dest_tool.mkdir(parents=True, exist_ok=True)
    dest_assets.mkdir(parents=True, exist_ok=True)
    for f in tool.iterdir():  # files only: tests/ (Playwright + model checks) stays in the course repo
        if f.is_file():
            shutil.copy2(f, dest_tool / f.name)
    assert not (dest_tool / "tests").exists()

    # Shared course assets the lab imports (follow the import graph).
    needed, todo = {"site.css", "tools-shared.css", "clustering-lab.css"}, []
    for f in tool.glob("*.js"):
        todo += re.findall(r'from\s+"\.\./\.\./assets/([^"]+)"', f.read_text(encoding="utf-8"))
    while todo:
        name = todo.pop()
        if name in needed:
            continue
        needed.add(name)
        todo += re.findall(r'from\s+"\./([^"]+)"', (assets / name).read_text(encoding="utf-8"))
    for name in sorted(needed):
        shutil.copy2(assets / name, dest_assets / name)
        if name.endswith(".css"):
            css = (dest_assets / name).read_text(encoding="utf-8")
            if GOOGLE_FONTS.search(css):
                fonts_prefix = base + "../fonts/"   # base = path from out/ to the docs root ("" or "../")
                css = fontface_css(fonts_prefix) + GOOGLE_FONTS.sub("", css)
                (dest_assets / name).write_text(css, encoding="utf-8")

    # Standalone header with the language switcher (platform nav/search are not deployed here).
    up = base + "../../"                   # from docs/<lang>/tools/<tool>/ back to the docs root
    page_rel = f"tools/{TOOL}/index.html"  # this page, from the docs root
    page = (dest_tool / "index.html").read_text(encoding="utf-8")
    page = re.sub(r'\s*<script src="\.\./\.\./assets/site\.js"></script>', "", page)
    page = page.replace('<html lang="en">', f'<html lang="{lang}">')
    header = (
        '<header class="site-header">\n    <div class="site-header-inner">\n'
        f'      <p class="brand"><a href="{up}index.html">{t["lab_brand"]}</a></p>\n'
        '      <nav class="site-nav" aria-label="Site">\n'
        f'        <a href="{up}index.html">{t["lab_nav_home"]}</a>\n'
        f'        <a href="{up}index.html#lessons">{t["lab_nav_lessons"]}</a>\n'
        f'{langs_nav(t, lang, up, page_rel)}\n'
        '      </nav>\n    </div>\n  </header>'
    )
    page = re.sub(r'<header class="site-header">.*?</header>', lambda _: header, page, flags=re.S)
    footer = f'<footer class="site-footer">{t["lab_footer"]}</footer>'
    if re.search(r'<footer class="site-footer">.*?</footer>', page, flags=re.S):
        page = re.sub(r'<footer class="site-footer">.*?</footer>', lambda _: footer, page, flags=re.S)
    else:
        page = page.replace("</body>", footer + "\n</body>")
    # Light/Dark theme, synced with the site page and the lesson player: the same localStorage key
    # ("site-theme") drives <html data-theme> here; the dark overrides below restyle the lab chrome (the
    # canvas stays the light "paper" the checker's colour test samples). platform/assets/ is not edited.
    theme = (
        '<script>\n'
        'try { var __t = localStorage.getItem("site-theme"); if (__t === "dark" || __t === "light") document.documentElement.dataset.theme = __t; } catch (e) {}\n'
        'window.addEventListener("storage", function (e) { if (e.key === "site-theme") document.documentElement.dataset.theme = (e.newValue === "dark" || e.newValue === "light") ? e.newValue : ""; });\n'
        '</script>\n'
        + LANGS_SCRIPT + "\n"
        '<style>\n'
        ':root[data-theme="dark"] { color-scheme: dark; --bg: #12100c; --bg-deep: #1b1915; --surface: #1b1915; --surface2: #26231d;\n'
        '  --ink: #ece7dc; --muted: #a8a294; --accent: #4ec3ae; --accent-hover: #6fd4c1; --accent-soft: #1d3a34; --line: #37332b;\n'
        '  --ok: #5fce93; --ok-bg: #16301f; --err: #ef8f8f; --err-bg: #3a1f1f; --shadow: 0 10px 30px rgba(0,0,0,.35); }\n'
        ':root[data-theme="dark"] body { background: var(--bg); color: var(--ink); }\n'
        ':root[data-theme="dark"] .site-header, :root[data-theme="dark"] .panel, :root[data-theme="dark"] .starter-note,\n'
        ':root[data-theme="dark"] .challenge, :root[data-theme="dark"] .metrics-pre, :root[data-theme="dark"] .site-footer { background: var(--surface); color: var(--ink); border-color: var(--line); }\n'
        ':root[data-theme="dark"] .btn { background: var(--surface2); color: var(--ink); border-color: var(--line); }\n'
        ':root[data-theme="dark"] .btn-primary { background: var(--accent); border-color: var(--accent); color: #10201c; }\n'
        ':root[data-theme="dark"] input, :root[data-theme="dark"] select { background: var(--surface2); color: var(--ink); border-color: var(--line); }\n'
        ':root[data-theme="dark"] .challenge-status.pass { color: var(--ok); } :root[data-theme="dark"] .challenge-status.fail { color: var(--err); }\n'
        ':root[data-theme="dark"] .langs { border-color: var(--line); }\n'
        ':root[data-theme="dark"] .langs a { color: var(--muted); }\n'
        ':root[data-theme="dark"] .langs a.on { background: var(--ink); color: var(--bg); }\n'
        '</style>\n'
    )
    page = page.replace("</head>", theme + "</head>")
    (dest_tool / "index.html").write_text(page, encoding="utf-8")
    # Mobile-first UI upgrade (2026-12-22): inject lab-mobile.css into the built lab page.
    # UI/CSS only — zero TTS, zero model/string changes. Reproducible on every build.
    _mob = SRC / "lab-mobile.css"
    if _mob.is_file():
        _p = dest_tool / "index.html"
        _t = _p.read_text(encoding="utf-8")
        if "lab-mobile-css" not in _t:
            _t = _t.replace("</head>", '<style id="lab-mobile-css">\n' + _mob.read_text(encoding="utf-8") + "\n</style>\n</head>")
            _p.write_text(_t, encoding="utf-8")


def check_strings_modules(repo: Path) -> None:
    """The French and Chinese copies of the lab's strings module must have the same shape as the English one
    (same keys recursively, same {placeholders} in every string) — checked once, before any build."""
    en_js = repo / TOOL_REL / STRINGS_JS
    copies = [I18N / lang / STRINGS_JS for lang in ("fr", "zh")]
    for c in copies:
        if not c.is_file():
            die(f"missing {c.relative_to(HERE)} (the {c.parent.name} copy of the lab strings module)")
    if not shutil.which("node"):
        die("node is needed to check the translated strings modules")
    check = subprocess.run(
        ["node", str(HERE / "tools/strings_shape.mjs"), str(en_js)] + [str(c) for c in copies],
        capture_output=True, text=True)
    if check.returncode:
        die("the translated strings modules do not match the lab's " + STRINGS_JS + ":\n" + check.stdout + check.stderr)


def translate_lab(out: Path, lang: str) -> None:
    """Apply i18n/<lang>/lab_strings.py to the <lang> copy; fail if the lab drifted. Then swap in the
    <lang> copy of the strings module (its shape was checked in check_strings_modules)."""
    root = I18N / lang
    table = load_module(root / "lab_strings.py", f"lab_strings_{lang}").STRINGS
    missing = []
    files: dict[str, str] = {}
    for rel, en, translated in table:
        path = out / rel
        text = files.get(rel) or path.read_text(encoding="utf-8")
        if en not in text:
            missing.append(f"{rel}: {en[:70]}")
            continue
        files[rel] = text.replace(en, translated)
    if missing:
        die(f"{lang} lab strings not found (the lab changed in eda-learning?). Update "
            f"i18n/{lang}/lab_strings.py:\n  " + "\n  ".join(missing))
    for rel, text in files.items():
        (out / rel).write_text(text, encoding="utf-8")
    shutil.copy2(root / STRINGS_JS, out / "tools" / TOOL / STRINGS_JS)


# ---------------------------------------------------------------- page

def render_markdown(path: Path) -> str:
    import markdown

    return markdown.markdown(path.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])


def transcript_html(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    parts = []
    for title, body in re.findall(r"^## Slide \d+ — (.+?)\n(.*?)(?=^## Slide |\Z)", text, flags=re.S | re.M):
        body = re.sub(r"```.*?```", "", body, flags=re.S)
        body = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        paras = [p.strip() for p in body.split("\n\n") if p.strip()]
        parts.append(f"<h3>{esc(title)}</h3>" + "".join(f"<p>{esc(p)}</p>" for p in paras))
    return "\n".join(parts)


def normalize_quiz(raw: dict) -> dict:
    """The module's quiz.json uses {module, questions: [{id, question, choices, answer, explain}]}; the site's
    quiz.js renders {items: [{id, type, prompt, choices, answer, explain}]}. Normalize either shape."""
    if "items" in raw:
        return raw
    items = [
        {"id": q.get("id", f"q{i + 1}"), "type": q.get("type", "multiple_choice"), "prompt": q["question"],
         "choices": q["choices"], "answer": q["answer"], "explain": q.get("explain", "")}
        for i, q in enumerate(raw["questions"])
    ]
    return {"id": raw.get("module", ""), "title": raw.get("title", ""), "items": items}


def check_sentences(repo: Path) -> None:
    """EN, FR and ZH have the same number of sentences in every slide (the subtitles of one language sit over the
    voice of another, sentence by sentence). Stops the build when they differ."""
    cs = load_module(HERE / "tools/check_sentences.py", "check_sentences")
    if cs.main(["--teacher", str(repo)]):
        die("the EN, FR and ZH transcripts do not have the same sentences per slide (see above)")


def build_language(repo: Path, out: Path, lang: str, base: str) -> dict:
    """Build one language into `out`. `base` is the path from `out` to the shared docs/ root ("" or "../")."""
    t = LANGS[lang]
    en_module = repo / MODULE_REL
    if lang == "en":
        transcript, examples_md, quiz_path = en_module / "transcript.md", en_module / "EXAMPLES.md", en_module / "quiz.json"
    elif lang == "fr":
        transcript, examples_md, quiz_path = FR_MODULE / "transcript.md", FR_ROOT / "EXAMPLES.md", FR_ROOT / "quiz.json"
    else:
        transcript, examples_md, quiz_path = ZH_MODULE / "transcript.md", ZH_ROOT / "EXAMPLES.md", ZH_ROOT / "quiz.json"
    for p in (transcript, examples_md, quiz_path):
        if not p.is_file():
            die(f"missing {p} (the {lang} source of the site)")

    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(transcript, out / "transcript.md")
    quiz = normalize_quiz(json.loads(quiz_path.read_text(encoding="utf-8")))
    (out / "quiz.json").write_text(json.dumps(quiz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Lab screenshot (tools/capture_lab.py makes site_src/img/lab-<lang>.png from the built lab).
    lab_img = ""
    shot = SRC / "img" / f"lab-{lang}.png"
    if shot.is_file():
        (out / "img").mkdir(exist_ok=True)
        shutil.copy2(shot, out / "img" / "lab-starter.png")
        webp(shot, out / "img" / "lab-starter.webp", 1100)
        lab_img = (f'<a href="tools/{TOOL}/index.html"><img src="img/lab-starter.webp" loading="lazy" '
                   f'alt="{esc(t["lab_img_alt"])}"></a>')

    # Browser lab (the French and Chinese copies are translated).
    copy_lab(repo, out, t, lang, base)
    if lang != "en":
        translate_lab(out, lang)

    nav_lessons, lessons = lessons_html(t, out)
    files = "\n".join(f'<a href="{base}{f}" download><code>{Path(f).name}</code><small>{esc(d)}</small></a>'
                      for f, d in t["files"])
    fill = {k: v for k, v in t.items() if isinstance(v, str)}
    fill.update({
        "base": base,
        "quiz_intro": t["quiz_intro"].format(n=len(quiz["items"])),
        "NAV_LESSONS": nav_lessons, "LESSONS": lessons, "LAB_IMG": lab_img,
        "LAB_ITEMS": "\n".join(f"<li>{esc(x)}</li>" for x in t["lab_items"]),
        "QUIZ_JSON": json.dumps(quiz, ensure_ascii=False).replace("</", "<\\/"),
        "EXAMPLES_HTML": render_markdown(examples_md),
        "EXAMPLE_FILES": files,
        "TRANSCRIPT": transcript_html(transcript),
        "LANGS_NAV": langs_nav(t, lang, base, "index.html"),
        "LANGS_SCRIPT": LANGS_SCRIPT,
        "ALT_LINKS": "\n".join(
            f'  <link rel="alternate" hreflang="{l}" href="{base}{LANG_PREFIX[l]}index.html">'
            for l in ("en", "fr", "zh") if l != lang),
    })
    page = (SRC / "index.html.tmpl").read_text(encoding="utf-8")
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: fill[m.group(1)] if m.group(1) in fill else die(f"no text for {{{{{m.group(1)}}}}}"), page)
    (out / "index.html").write_text(page, encoding="utf-8")
    return {"lessons": lessons_ready(out), "image": bool(lab_img)}


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True, type=Path, help="path to your eda-learning clone")
    ap.add_argument("--out", default=HERE / "docs", type=Path, help="output folder (default: docs/)")
    args = ap.parse_args()
    repo = args.repo.expanduser().resolve()
    if not (repo / MODULE_REL / "transcript.md").is_file() or not (repo / TOOL_REL / "index.html").is_file():
        die(f"{repo} does not look like eda-learning with the Lab 04 upgrade applied")
    check_sentences(repo)
    check_strings_modules(repo)

    out = args.out.resolve()
    # Built lessons (docs/lessons, docs/fr/lessons, docs/zh/lessons) are not made by this script: keep them across
    # the rebuild.
    keep = HERE / ".cache/lessons-keep"   # (a crashed run leaves them here: the next run puts them back)
    for rel in ("lessons", "fr/lessons", "zh/lessons"):
        if (out / rel).is_dir():
            shutil.rmtree(keep / rel, ignore_errors=True)
            (keep / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(out / rel), str(keep / rel))
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    shutil.copytree(SRC / "fonts", out / "fonts")
    (out / "page.css").write_text(fontface_css("fonts/") + (SRC / "page.css").read_text(encoding="utf-8"), encoding="utf-8")
    shutil.copy2(SRC / "quiz.js", out / "quiz.js")
    (out / "examples").mkdir()
    for f, _ in LANGS["en"]["files"]:  # code files are shared by all languages
        shutil.copy2(repo / MODULE_REL / f, out / f)

    for rel in ("lessons", "fr/lessons", "zh/lessons"):  # back before the pages are built: they look for the lesson folders
        if (keep / rel).is_dir():
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(keep / rel), str(out / rel))
    report = {
        "en": build_language(repo, out, "en", ""),
        "fr": build_language(repo, out / "fr", "fr", "../"),
        "zh": build_language(repo, out / "zh", "zh", "../"),
    }
    size = sum(p.stat().st_size for p in out.rglob("*") if p.is_file()) / 1e6
    for lang, r in report.items():
        print(f"[{lang}] lesson player: {'yes' if r['lessons'] else 'not built yet (section hidden)'}, lab screenshot: {'yes' if r['image'] else 'no'}")
    print(f"Built {out} ({size:.1f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
