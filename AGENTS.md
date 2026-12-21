# AGENTS.md — how to work in this repo (Lab 04, Stage 5 done; Stage 5b and Stage 6 next)

You are the coding agent for `eda-pattern_matching-module-lab4`: a trilingual (EN/FR/ZH) lessons-only
GitHub Pages site for Lab 04 (single-layer region, width) of the eda-learning pattern matching course.
Stage 5 (site) is done; the remaining work is **Stage 5b** (five animated lessons, one conversation per part,
scene `pattern`) and **Stage 6** (hand-off).

## Where everything is

| What | Path |
|---|---|
| Site builder (trilingual) | `build_site.py` (PARTS = slide ranges; LANGS from `i18n/strings.py`) |
| Page shell / styles / fonts / quiz renderer | `site_src/` |
| Page strings EN/FR/ZH | `i18n/strings.py` |
| FR / ZH sources | `i18n/fr/`, `i18n/zh/` (transcript.md per module, EXAMPLES.md, quiz.json, `<tool>-strings.js` copies, `lab_strings.py`) |
| Checks | `tools/check_sentences.py` (EN=FR=ZH sentences per slide), `tools/strings_shape.mjs` (lab strings same shape), `tools/test_site.py`, `tools/test_lab_site.py`, `tools/capture_lab.py` |
| Lesson plans (authoritative for storyboards) | `../tools/lab04-notes/LESSON_PLANS.md` |
| Stage record | `../eda-learning-lab04/courses/learn_pattern_matching/module01-05-single-layer-region/UPGRADE_NOTES.md` |
| Lesson data (Stage 5b `--data`) | `python3 examples/width_check.py --json` in the teacher clone's module folder |
| Lesson engine skill | `~/.vibe/skills/lesson-animator/` (v5.9, scene `pattern`) |

Environment: use `/home/capeur/eda-venv/bin/python` (call it `P`), `export PYTHONDONTWRITEBYTECODE=1`.

## Hard rules

1. **Never modify the teacher's clone** (`../eda-learning-lab04`). Read from it only.
2. **Every number comes from running code** (`examples/width_check.py`), never from mental arithmetic.
3. **One storyboard per part, all three languages in it** (`en`, `fr`, `zh` on every text and anchor; `word#1` =
   second occurrence). Anchors are searched only inside their slide; CJK anchors resolve like Latin ones.
4. **Follow `LESSON_PLANS.md` exactly** for timeline, show windows, headlines, claims, pauses, chapters and the
   card; record deviations in the part's README. Width-only: no `gap` key, no Pair bench mode, no space claims.
5. **Draft timing first** (`draft_timing.py`, silent): 0 errors, 0 warnings before anything else. Voices
   (`voice_build.py`) need edge-tts over the VPN; if a network step stalls for a minute, stop, ask for a VPN
   switch, rerun (finished sentences are cached).
6. **Run the checker before showing anything** (`check_lesson.py`, 0 errors, 0 warnings) and look at the contact
   sheets of every language.
7. Commit `lessons/*/storyboard.json` + `README.md` + `docs/*/lessons` when the user asks; `build/` and `.cache/`
   stay ignored. The user commits and pushes; Pages on main `/docs`.

## Per-part workflow (Stage 5b)

For each part N (1..5; slide ranges in `build_site.py` PARTS: 1-5, 6-10, 11-16, 17-23, 24-30):

1. Read `LESSON_PLANS.md` → "Part N", the storyboard reference (`~/.vibe/skills/lesson-animator/reference/storyboard.md`,
   pattern section), and the previous part's `lessons/part-N/storyboard.json` as format example.
2. Write `lessons/part-N/storyboard.json` and `lessons/part-N/README.md`. 1-2 mid-part Pause & Predict checkpoints
   (`questions[]`, each with its own `{"type": "question", "q": i}` overlay, placed BEFORE the reveal) plus the
   closing question; options carry `"correct"`.
3. Draft timing both voices, then voices EN `en-US-AndrewMultilingualNeural` + FR `fr-FR-RemyMultilingualNeural`
   at `--rate=-4%` (ZH has no voice: subtitles only via `subs_build.py`); build EN + FR part pages with `--subs`
   (each language gets the others) and the ZH part page; `check_lesson.py` 0 errors / 0 warnings on all three.
4. `build_player.py` for all three languages (EN/FR/ZH players, `--other` links to the other two, `--back`
   `../index.html#lessons`, `--next-url ../tools/single-layer-region/index.html`, `--storage-key lab04-lessons`,
   `--titles` = the `part_titles` of `i18n/strings.py`); rebuild the site; serve docs on 8090; run
    `tools/test_site.py` (its lesson gates — part-1 auto-load, theme into the iframe, ZH player — activate once
   the players exist) and `tools/test_lab_site.py`; stop the server.

## After the last part (Stage 6)

Rebuild, rerun both tests, write `WHAT_CHANGED.md` (with the teacher list from UPGRADE_NOTES.md), copy
UPGRADE_NOTES.md to `../tools/lab04-notes/`, delete it from the module, and remind the user: commit and push,
Pages on main `/docs`. Write the root `HOW_IT_WAS_MADE.md` (five sections per the auto-lab Gate 5 deliverable)
and fold any discovered bug or reusable check into `~/.vibe/skills/` (Step 7) before pushing.

## Known open items (do not silently change)

- The ZH transcript and ZH strings are machine translations; a native reader must check them before publishing.
- The lab keeps the technical tokens `thin` / `min_width` untranslated in all languages (Python API names);
  FR keeps the chrome words `Start` / `Check` untranslated, ZH translates them (开始 / 检查) — both are
  internally consistent and covered by the tests.
- The module's old slides, audio, video and frames in the teacher clone no longer match the rewritten
  transcript (lessons-only decision); they stay untouched there (teacher-list item for Stage 6).
