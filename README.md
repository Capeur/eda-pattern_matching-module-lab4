# eda-pattern_matching-module-lab4

Trilingual (EN / FR / 中文) lessons-only GitHub Pages site for **Lab 04 — Single-layer region (width)** of the
[EDA Algorithms Platform](https://github.com/yongfu-li/eda-learning) pattern matching course
(`courses/learn_pattern_matching/module01-05-single-layer-region`).

- `docs/` — English page + lab · `docs/fr/` — French · `docs/zh/` — Chinese. Every shell carries the
  **EN | FR | 中文** switcher (it rewrites the URL language segment, keeps the hash and preserves the theme) and a
  **Light/Dark** toggle persisted in `localStorage["site-theme"]`, synced live into the lesson player, the lesson
  pages and the lab via the `storage` event.
- Lessons-only: no slide video, no video parts, no deck. The media are the animated lessons of the
  lesson-animator (`docs/<lang>/lessons/`, one player with the five parts per language), built in Stage 5b; the
  page shows the player only once `docs/<lang>/lessons/index.html` exists.
- The browser lab (`docs/<lang>/tools/single-layer-region/`) is the Stage 4 rebuild: pure model + strings + UI on
  the shared `createChallengeLab` chrome, ten challenges behind a strict userActed gate (nothing passes on load,
  Start, a preset or the study reveal), and five pedagogy widgets that are pure views of the model.

## Build and test

```bash
/home/capeur/eda-venv/bin/python build_site.py --repo ../eda-learning-lab04     # EN from the clone, FR/ZH from i18n/
/home/capeur/eda-venv/bin/python /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090 &
/home/capeur/eda-venv/bin/python tools/test_site.py        # shells, switcher, theme, quiz, lessons (once built)
/home/capeur/eda-venv/bin/python tools/test_lab_site.py    # the lab's challenges and widgets, EN/FR/ZH
kill %1                                                    # stop serve.py
```

`tools/check_sentences.py` (run first by the build) enforces the same sentence count per slide across the EN, FR
and ZH transcripts; `tools/strings_shape.mjs` (run by the build) enforces the same shape of the lab strings module
across the three languages. `tools/capture_lab.py` regenerates the lab screenshots (`site_src/img/lab-<lang>.png`);
rebuild after capturing.

## Sources

| What | Where |
|---|---|
| EN transcript, EXAMPLES.md, quiz.json, examples/ | teacher clone `../eda-learning-lab04`, `courses/learn_pattern_matching/module01-05-single-layer-region/` |
| Browser lab (model, strings, UI, page) | teacher clone `platform/tools/single-layer-region/` (tests/ stays there) |
| FR / ZH translations | `i18n/fr/`, `i18n/zh/` (transcripts, EXAMPLES.md, quiz.json, lab strings module copies, lab_strings.py) |
| Page strings (EN/FR/ZH) | `i18n/strings.py` |
| Page shell, styles, fonts, quiz renderer | `site_src/` |
| Stage record | `UPGRADE_NOTES.md` in the teacher clone's module folder; lesson plans in `../tools/lab04-notes/` |

The ZH transcript and ZH strings are machine translations pending a native-reader check before publishing.
