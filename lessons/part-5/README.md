# Part 5 — Your turn, and what comes next (slides 24–30)

Stage 5b lesson, scene `pattern` (lesson-animator v5.9). One storyboard drives EN, FR and ZH
(`en`/`fr`/`zh` on every text and anchor). Plan: `../../tools/lab04-notes/LESSON_PLANS.md` → "Part 5".
Last part of Lab 04: it answers Part 4's closing card ("Three."), walks through the learner's turn
(browser lab + Python track), recaps the six points to remember, and owns the Lab 05 handoff hook.

## Inputs

| Input | Value |
|---|---|
| Transcript EN | `eda-learning-lab04/courses/learn_pattern_matching/module01-05-single-layer-region/transcript.md` slides 24–30 (36 sentences) |
| Transcript FR | `i18n/fr/module01-05-single-layer-region/transcript.md` slides 24–30 (36 sentences) |
| Transcript ZH | `i18n/zh/module01-05-single-layer-region/transcript.md` slides 24–30 (36 sentences) |
| Data (`--data`) | `lessons/part-5/width-check.json` = `examples/width_check.py --json` run in the teacher clone's module folder (canonical `tiny_patterns.json`; rules carry `min_width` only, so the engine derives width markers only) — byte-identical to Parts 1–4 |
| Voices | EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, ZH `zh-CN-YunxiNeural`, all `--rate=-4%` |
| Output | `docs/lessons/part-5/` (EN), `docs/fr/lessons/part-5/` (FR), `docs/zh/lessons/part-5/` (ZH) |

## Curriculum gates (CURRICULUM_MAP.md, Lab 04 row)

- **(a) Intro bridge from Lab 03:** spoken in Part 1 (slide 1); this part opens by *answering* Part 4's
  card ("Three. All three shapes on M1 break at five.", slide 24) — the answer chain Part 1 → 2 → 3 → 4 → 5
  completes here. No Lab 03 reference sentence occurs in this part.
- **(b) Zero overlap:** width-only part. No `gap` timeline key, no `space` claim, no pair/projection
  re-teaching. The bench's Pair mode is Lab 03's widget and is never used by this storyboard (engine
  default; Wish 1 in the plan). The width measurement overlay is this lab's own widget. The slider and
  trace table of slides 26–27 are this lab's own Stage 4 browser-lab widgets — referenced in narration,
  approximated with `tags` only (Wishes 3/6); no widget is rebuilt here.
- **(c) Handoff to Lab 05:** **this part owns it** (slide 30 + the closing card). The hook is the
  CURRICULUM_MAP Lab 04 row sentence: "Checking every shape one at a time is manual work — Lab 05
  systematizes it with scanline events, sorted by position." Scanline events are named in exactly one
  narration sentence, one headline `sub` and one card option — no scanline widget, no event list, no
  teaching of the sweep.
- **(d) N+1 ban:** no scanline events on stage, no enclosure, no boolean ops, no marker emit/count
  pipeline, no cross-layer pairs. The `markers` track shows only the canonical width marker on D
  (carried over from Part 4; re-popped once at `@python28` as the Python-track accent). The limit-five
  count of slide 24 and the limit-one pass of slide 25 stay overlay-only (tags/headline) — the
  canonical dataset holds one marker, so the `markers` track cannot show them (plan's "Consequence",
  Wishes 2–3; `stage3_facts.py` checks the numbers).

## Storyboard notes and deviations from LESSON_PLANS.md

1. **Plan's `{ "at": "@Three", "camera": "chip", "hl": ["A","B","D"] }` key dropped** — a no-op against
   `initial` (same camera and hl), and the engine registers the initial state as a track key at t = 0,
   so the plan's key would only add a second key ~0.2 s in. Same precedent as Part 4 deviations 1/4.
2. **Plan's `{ "at": "@Remember", "camera": "chip", "focus": "all" }` split into three keys.**
   (a) A camera key AT the mid-card anchor freezes mid-glide at the pause frame (Part 4 deviation 2
   precedent), so the pull-back happens earlier, at `@same28` (slide 28 sentence 26, "The same rules
   apply in both tracks" — leaving the Python-track detail). (b) The target shot is the custom
   `[400, 285, 800]` instead of the plan's `chip`: in chip view the D marker flag sits at y ≈ 42–48 %
   and collides with any top-right recap vocab, and in `full` view the centered question card
   (x ≈ 28–72 %, y ≈ 22–78 %) hides the flag, making the planned `pop marker:0` reaction invisible.
   The custom shot keeps the whole chip in frame, puts D + its flag right of the card (x ≈ 74–86 %)
   and A/B below it (y ≈ 78–88 %) — all three mid-card reaction targets stay visible — and leaves the
   top band (y < 30 %) free for the recap vocab columns (C's top edge sits at y ≈ 36 % in this shot).
   (c) The pre-card key `@remember29-0.4` carries only `dim 0.25` + `focus all` + `hl []` (the Part
   1/3/4 dim-bracket pattern; dimmed layers are excluded from the checker's collision test, so the
   card never covers a shape); `dim` is restored at `@remember29+2.6`.
3. **Plan's `{ "at": "@Checking", "camera": "chip" }` dropped** — the camera stays on the custom wide
   shot through slide 30 (continuity with deviation 2; the handoff talk needs no zoom).
4. **Plan's `{ "at": "slide:30", "dim": 0.25 }` implemented as `@next30-0.4`** — `slide:30` resolves to
   the first word of slide 30 (`@checking30`), which would dim the whole handoff narration. Same
   deviation as Parts 1/3/4.
5. **The recap vocab is split into two 3-item columns** (plan lists one 6-item vocab). Measured on
   built frames, one vocab item is ≈ 9.6 % of stage height, so a 6-item stack from y 1 ends at
   y ≈ 58 % and covers the D marker flag (y ≈ 52–57 % in wide shots) — a real overlap found by frame
   capture, the same class as Part 4 deviations 8–10. Two columns of three (x 38 and x 71, y 1, each
   ending ≈ y 30 %) clear C (top ≈ 36 %), the flag and every shape in the custom shot. Item order and
   anchors are unchanged; column A (Thin, Area, Marker) closes at `@checking30`, column B (Equality,
   Own layer, No rule) at `@checking30+2.0` so the last item (`@skipped29`, last word of sentence 32)
   stays on screen ≥ 2 s (checker min-text rule) — column B sits at x ≥ 71 %, clear of the slide-30
   headline, so the 2 s linger is invisible.
6. **Mid-card hint added** (the plan lists text + options only; every Parts 1–4 card carries a hint) —
   worded so it does not answer the question ("Every shape's thin and limit are already known from
   Parts 2-4.").
7. **Pause added after `@remember29` (1.6 s)** so the recap vocab's first item (`@thin29`) starts after
   the mid-card window closes (`@remember29+2.6`); without it the card fade-out and the vocab fade-in
   overlap by ~1 s. A beat after "Remember." before the recap list is also pacing-natural.
8. **Slide 26/28 headlines carry `size: 3.6`** (design-rules FR room): in the D close-up the marker
   flag sits top-center (y ≈ 16–24 %), and a default-size headline wrapping to two lines could reach
   it. Verified one line in EN and FR on built frames.
9. **The plan's `@Python` key keeps `markers: 1`** although the track already holds 1 from `initial`:
   the same-value key re-arms the marker segment, so the D flag re-pops at `@python28` as the
   Python-track accent ("Check that exactly one marker comes back"). Verified on frames.

## Checks (results, 2026-12-21)

- `build/part-5/check_anchors.py` (scratch, gitignored): all 22 anchors resolve to the planned sentence
  in EN, FR and ZH (66/66), using lessonlib's own matching. Notable per-language anchor choices:
  `break24` = "break#0" / "enfreignent#0" / "违规#0", `three25` ZH = "调回#0" (the ZH sentence carries
  the digit 3, not 三), `one25` = "one#0" / "même#0" / "甚至#0", `same28` = "same#0" / "mêmes#0" / "同样#0".
- Draft timing (silent) EN 117.5 s / FR 136.5 s → `check_lesson.py`: **0 errors, 0 warnings** both
  (claims 4/4, pattern data 7/7 all equal, 2 checkpoints each — EN at 83.7 s / 114.8 s, FR 97.6 s /
  133.8 s). Contact sheets looked at for both languages.
- Visual review captures (`build/part-5/frame-*.png`, scratch, via Playwright `render(t)` + one
  real-playback capture of the mid-card at its auto-pause): caught one real defect the checker cannot
  see (SVG marker flags are neither dimmed nor collision-checked) — the single 6-item vocab covered the
  D flag (fixed by deviation 5) and the centered card hid the flag in `full` view, which would have
  made the `pop marker:0` reaction invisible (fixed by deviation 2b). After the fixes: two-column vocab
  clear of the flag in EN and FR, D + flag fully visible right of the live mid-card with all 3 option
  buttons and Skip/Continue live, FR width badge inside the right edge in the D close-up, closing card
  clean over the dimmed scene.
- Voices (edge-tts, `--rate=-4%`, `LD_LIBRARY_PATH` unset): the `.cache/voice` cache was already warm
  for all 108 sentences (0 missing, 0 GAVE UP in all three languages), so `voice_build.py` ran entirely
  from cache: EN 136.2 s / FR 154.7 s / ZH 157.8 s, **words=exact** for all three (272 / 291 / 248 word
  timings, every sentence carries words).
- ZH subs via `subs_build.py --against timing-en.json`: 36 sentences, lined up with the voice.
- Final pages `docs/lessons/part-5`, `docs/fr/lessons/part-5`, `docs/zh/lessons/part-5` (EN/FR pages
  with `--subs` for the other two languages; the ZH page with the ZH voice + EN/FR subs) →
  `check_lesson.py` on all three: **0 errors, 0 warnings** (claims 4/4, pattern data 7/7 all equal,
  2 checkpoints each — EN at 95.7 s / 133.2 s, FR 110.4 s / 151.1 s, ZH 113.6 s / 154.2 s; ZH CJK
  anchors resolve against the real edge-tts word boundaries exactly like Latin ones). Contact sheets
  looked at for all three languages.
- `build_player.py` EN/FR/ZH (5 parts each, titles from `i18n/strings.py part_titles`,
  `--storage-key lab04-lessons`, `--back ../index.html#lessons`,
  `--next-url ../tools/single-layer-region/index.html`), site rebuilt with
  `build_site.py --repo <teacher clone>`, served with `serve.py docs 8090`:
  `tools/test_site.py` **352 checks, 0 failed** (incl. the per-part-5 gates in en/fr/zh —
  `__lesson.errors` empty, `pattern.dataDiffer = 0` (7 checks, 1 marker), subtitles menus offering the
  other two languages, Sounds button, audio 200, the language link carrying `#part-5` — and 120 zh
  checks) and `tools/test_lab_site.py` **428 checks, 0 failed**. Server stopped afterwards (verified:
  port 8090 closed, no serve.py process). Not committed (user commits and pushes).

## Known cosmetic issue (same as Parts 2–4, Stage 6 skill-improvement candidate)

The pattern scene's verdict-badge width formula (`text.length * 7.2 + 18` in `drawWidth`/`drawGap`/
`drawMarker`, `engine/lesson-engine.js`) underestimates CJK glyph width, so ZH badge text overflows its
rounded rect by a few px on each side. Identical in Parts 2–4's shipped ZH pages — engine-level, not a
Part 5 regression; the text stays fully on-stage and readable.

## Build commands (from the site repo root, `P=/home/capeur/eda-venv/bin/python`, `SK=~/.vibe/skills/lesson-animator`)

```bash
# drafts (silent)
$P $SK/scripts/draft_timing.py --transcript <EN transcript> --slides 24-30 --lang en --storyboard lessons/part-5/storyboard.json --repo <teacher clone> --out-audio build/part-5/draft-en.m4a --out-timing build/part-5/draft-timing-en.json
$P $SK/scripts/draft_timing.py --transcript i18n/fr/.../transcript.md --slides 24-30 --lang fr --storyboard lessons/part-5/storyboard.json --out-audio build/part-5/draft-fr.m4a --out-timing build/part-5/draft-timing-fr.json
$P $SK/scripts/build_lesson.py --storyboard lessons/part-5/storyboard.json --timing build/part-5/draft-timing-en.json --audio build/part-5/draft-en.m4a --lang en --out build/part-5/en --fonts site_src/fonts --storage-key lab04-lesson-speed --data lessons/part-5/width-check.json
# ... same for fr ...
$P $SK/scripts/check_lesson.py build/part-5/en/index.html build/part-5/fr/index.html --sheets build/part-5/check

# voices (unset LD_LIBRARY_PATH first; prefetch first if the cache is cold)
unset LD_LIBRARY_PATH
bash build/part-5/prefetch_all.sh     # EN (--repo <teacher clone>) + FR + ZH into .cache/voice
bash build/part-5/post_prefetch.sh    # voice_build x3 (cached) + words=exact assert + subs + final builds + check_lesson
bash build/part-5/complete_part5.sh   # players x3 + site rebuild + test_site.py + test_lab_site.py, server stopped
```
