# Part 4 — Per-layer limits and the marker (slides 17–23)

Stage 5b lesson, scene `pattern` (lesson-animator v5.9). One storyboard drives EN, FR and ZH
(`en`/`fr`/`zh` on every text and anchor). Plan: `../../tools/lab04-notes/LESSON_PLANS.md` → "Part 4".

## Inputs

| Input | Value |
|---|---|
| Transcript EN | `eda-learning-lab04/courses/learn_pattern_matching/module01-05-single-layer-region/transcript.md` slides 17–23 (36 sentences) |
| Transcript FR | `i18n/fr/module01-05-single-layer-region/transcript.md` slides 17–23 (36 sentences) |
| Transcript ZH | `i18n/zh/module01-05-single-layer-region/transcript.md` slides 17–23 (36 sentences) |
| Data (`--data`) | `lessons/part-4/width-check.json` = `examples/width_check.py --json` run in the teacher clone's module folder (canonical `tiny_patterns.json`; rules carry `min_width` only, so the engine derives width markers only) — byte-identical to Parts 1–3 |
| Voices | EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, ZH `zh-CN-YunxiNeural`, all `--rate=-4%` |
| Output | `docs/lessons/part-4/` (EN), `docs/fr/lessons/part-4/` (FR), `docs/zh/lessons/part-4/` (ZH) |

## Curriculum gates (CURRICULUM_MAP.md, Lab 04 row)

- **(a) Intro bridge from Lab 03:** spoken in Part 1 (slide 1); this part opens by *answering* Part 3's
  card ("No. The thin of A is four.", slide 17) — the answer chain Part 1 → 2 → 3 → 4 → 5. The Lab 03
  marker-schema reference is exactly one sentence (slide 21, sentence 23) and gets a `sub` overlay only,
  no scene widget.
- **(b) Zero overlap:** width-only part. No `gap` timeline key, no `space` claim, no pair/projection
  re-teaching. The bench's Pair mode is Lab 03's widget and is never used by this storyboard (engine
  default; Wish 1 in the plan). The width measurement overlay is this lab's own widget.
- **(c) Handoff to Lab 05:** belongs to Part 5 (slide 30), not this part. The closing card's correct
  reply only points forward ("Part 5 counts them") — the answer chain, not the handoff hook.
- **(d) N+1 ban:** no scanline events, no enclosure, no boolean ops, no marker emit/count pipeline. The
  `markers` track shows only the canonical width marker on D (this lab's golden reveal, slide 22); the
  limit-five count of slide 23 stays inside the closing card (overlay-only, answered by Part 5) — nothing
  from Lab 05+ leaks onto the stage.

## Storyboard notes and deviations from LESSON_PLANS.md

1. **Plan's `{ "at": "@No", "camera": "A", "width": "A" }` key dropped; `width: "A"` moved into
   `initial`.** `initial` already carries `camera: "A"`, and the engine registers the initial state as a
   track key at t = 0 for every track, so the plan's key would add a second camera/width key ~0.25 s
   after it — tripping the checker's cut-short-move warning (camera move 1.3 s, width 0.5 s). Same
   precedent as Part 2 deviation 1 and Part 3 deviation 1. The green badge `min(w,h) = 4 · min width 3`
   on A is on screen from t = 0: the visual answer to Part 3's closing card, exactly the Part 2 pattern
   ("the measurement carries over from the answer sentence").
2. **Plan's `{ "at": "@limit", "camera": "chip", "width": "none", "hl": [] }` split around the mid-part
   card.** The engine seeks the audio exactly to a question's `at` and freezes the frame there, so a move
   key AT the card anchor would be frozen at 0 progress — and the width A badge would stay fully visible
   behind the card (v5.4 no-spoiler rule; Part 2 deviation 2 precedent). Implemented as the Part 1/3 dim
   bracket: `{ "@limit17-0.4": dim 0.25, width none, hl [] }` + `{ "@limit17+2.6": dim 1, camera chip }`.
   On resume the camera glides to the chip during sentence 6 ("Each shape is judged by its own layer's
   limit").
3. **`focus: "all"` added at `@limit17-0.4`** (the plan keeps focus M1 until `@sits18`). At the pause
   frame the camera is still the A close-up; with focus M1, shape C — the mid-part card's reaction
   target — would be dimmed to 22 % and nearly off-frame, making the planned pulse/shake reactions
   invisible. Focus all keeps C visible and matches sentence 6 (all layers in view while the per-layer
   idea is stated).
4. **Plan's `{ "at": "@Some", "camera": "chip" }` dropped** — a no-op (the camera is already chip from
   `@identical19`); no-op keys are visual no-ops (Part 3 deviation 1 precedent).
5. **Plan's `{ "at": "slide:23", "dim": 0.25, "hl": [] }` implemented as `@pause23-0.4`.** `slide:23`
   resolves to the first word of slide 23 (`@raise23`), which would dim the scene during the whole
   limit-five setup and contradict the same plan's `hl: ["A","B","D"]` at `@raise23`. Same deviation as
   Part 1 (plan said `slide:5`) and Part 3 (plan said `slide:16`).
6. **The plan's single `@marker` anchor names two different slides** (the S17 "no marker" stamp and the
   S22 `markers` key); anchors are searched only inside their slide, so they were split into `nomarker17`
   (slide 17, sentence 4) and `marker22` (slide 22, sentence 30).
7. **S17's "no marker" verdict carried by a `tag`** ("no marker for A", bottom-left), not the plan's
   `stamp` — same precedent as Part 3 deviation 5 (a stamp's rotated bounding box cannot clear the shapes
   in a close-up).
8. **S21 camera: the plan's `camera: "D"` at `@matcher21` moved to the chip for S21, with a new
   `camera: "D"` key at `slide:22`.** In the D close-up the engine-drawn width badge beside D (SVG
   overlay — not dimmed, not collision-checked) overlapped the 5-item vocab's last items; in chip view
   the badge sits low (y ≈ 63–70 %) and the vocab (top-right, items end ≈ y 50 %) is clear. S22 keeps the
   plan's D close-up for the marker pop; its headline starts at `@order22`, after the `slide:22` camera
   move settles (Part 3 deviation 4 pattern).
9. **`width: "none"` added at `@raise23`** (the plan keeps the width D measurement on through S23). The
   measurement overlays and marker badges live outside the dimmed scene group, so at the bigq they stay
   full-opacity and overlapped the bigq text; the measurement has done its job in S21–S22.
10. **Bigq at `y 4` (Parts 1/3 used `y 15`), anchored at `@pause23` instead of the plan's `@markers`.**
    In chip view the D marker flag sits at y ≈ 42–48 % and overlapped the bigq text line at `y 15`;
    `y 4` clears it. `@pause23` (first word of the pause sentence) gives the full sentence for the
    checker's 2 s min-text rule (Part 3 deviation 3 pattern).
11. **Show window `highlight` bounded `[@raise23, @pause23-0.4]`** instead of "to end" — the plan's own
    timeline clears `hl` at the closing dim, so the rings must not persist through the closing card.
12. **Mid-part card hint added** (the plan lists text + options only; every Parts 1–3 card carries a
    hint) — worded so it does not answer the question ("The shape's width, height and thin are already
    measured.").
13. **S17 tag window ends at `@limit17`** (first draft ended at `@limit17-0.4`): the first EN draft
    warned the tag was on screen 1.96 s < the 2 s min-text.

## Checks (results, 2026-12-21)

- `build/part-4/check_anchors.py` (scratch, gitignored): all 23 anchors resolve to the planned sentence
  in EN, FR and ZH (69/69), using lessonlib's own matching. Notable per-language anchor choices:
  `sits18` = "sits" / "sur#0" / "在#0" (the FR and ZH sentences do not contain "sits"), `no17` =
  "No#0" / "Non#0" / "不#0", `identical19` ZH = "相同#0".
- Draft timing (silent) EN 110.3 s / FR 129.6 s → `check_lesson.py`: **0 errors, 0 warnings** both
  (first EN run had 1 warning — deviation 13 — fixed; re-run clean). Contact sheets looked at for both.
- Visual review captures (`build/part-4/frame-*.png`, scratch, via Playwright `render(t)`): caught two
  real defects the checker cannot see (SVG measurement overlays and marker badges are neither dimmed nor
  collision-checked) — the bigq overlapped by the width badge + marker flag (fixed by deviations 9–10)
  and the vocab's last item overlapped by the width badge in the D close-up (fixed by deviation 8).
  A real-playback capture confirmed the mid-part card auto-pauses at 8.5 s with all 3 option buttons and
  Skip/Continue live (`.qbtns` is `display:none` unless the stage holds `asking`, so static renders do
  not show the options — not a defect).
- Voices (edge-tts, `--rate=-4%`, `LD_LIBRARY_PATH` unset): the `.cache/voice` cache was already warm
  for all 108 sentences (0 missing, 0 GAVE UP in all three languages), so `voice_build.py` ran entirely
  from cache: EN 129.5 s / FR 146.6 s / ZH 155.6 s, **words=exact** for all three (274 / 292 / 282 word
  timings, every sentence carries words).
- ZH subs via `subs_build.py --against timing-en.json`: 36 sentences, lined up with the voice.
- Final pages `docs/lessons/part-4`, `docs/fr/lessons/part-4`, `docs/zh/lessons/part-4` (each with
  `--subs` for the other two languages) → `check_lesson.py` on all three: **0 errors, 0 warnings**
  (claims 4/4, pattern data 7/7 all equal, 2 checkpoints each — EN at 11.4 s / 126.4 s, FR 13.1 s /
  143.0 s, ZH 14.3 s / 152.0 s; ZH CJK anchors resolve against the real edge-tts word boundaries exactly
  like Latin ones). Contact sheets looked at for all three languages.
- `build_player.py` EN/FR/ZH (4 parts each, titles from `i18n/strings.py part_titles`,
  `--storage-key lab04-lessons`, `--back ../index.html#lessons`,
  `--next-url ../tools/single-layer-region/index.html`), site rebuilt with
  `build_site.py --repo <teacher clone>`, served with `serve.py docs 8090`:
  `tools/test_site.py` **334 checks, 0 failed** (incl. the per-part-4 gates in en/fr/zh —
  `__lesson.errors` empty, `pattern.dataDiffer = 0`, subtitles menus offering the other two languages,
  Sounds button, audio 200, the language link carrying `#part-4` — and 114 zh checks) and
  `tools/test_lab_site.py` **428 checks, 0 failed**. Server stopped afterwards (verified: port 8090
  closed, no serve.py process). Not committed (user commits and pushes).

## Known cosmetic issue (same as Parts 2–3, Stage 6 skill-improvement candidate)

The pattern scene's verdict-badge width formula (`text.length * 7.2 + 18` in `drawWidth`/`drawGap`/
`drawMarker`, `engine/lesson-engine.js`) underestimates CJK glyph width, so ZH badge text overflows its
rounded rect by a few px on each side (e.g. "min(w,h) = 4 · 最小线宽 3"). Identical in Parts 2–3's
shipped ZH pages — engine-level, not a Part 4 regression; the text stays fully on-stage and readable.
Candidate fix for lesson-animator: measure CJK glyphs wider (or use `getComputedTextLength()` after
render).

## edge-tts note (same pipeline as Parts 1–3, reusable for part 5)

`build/part-4/prefetch_all.sh` warms `.cache/voice` with `prefetch_voice.py` (copied from Part 3; same
cache key sha1(`voice|rate|text`)[:16], 5 s gap, up to 15 tries with 5·attempt s backoff capped 25 s,
fails fast on missing word boundaries) for EN/FR/ZH sequentially; `build/part-4/post_prefetch.sh` then
runs `voice_build.py` ×3 from cache, asserts `words=exact`, builds the ZH subs, builds the three final
pages with `--subs`, and runs `check_lesson.py` on all three. `build/part-4/complete_part4.sh` runs the
players ×3, the site rebuild and both test suites, and stops the server.

## Build commands (from the site repo root, `P=/home/capeur/eda-venv/bin/python`, `SK=~/.vibe/skills/lesson-animator`)

```bash
# drafts (silent)
$P $SK/scripts/draft_timing.py --transcript <EN transcript> --slides 17-23 --lang en --storyboard lessons/part-4/storyboard.json --repo <teacher clone> --out-audio build/part-4/draft-en.m4a --out-timing build/part-4/draft-timing-en.json
$P $SK/scripts/draft_timing.py --transcript i18n/fr/.../transcript.md --slides 17-23 --lang fr --storyboard lessons/part-4/storyboard.json --out-audio build/part-4/draft-fr.m4a --out-timing build/part-4/draft-timing-fr.json
$P $SK/scripts/build_lesson.py --storyboard lessons/part-4/storyboard.json --timing build/part-4/draft-timing-en.json --audio build/part-4/draft-en.m4a --lang en --out build/part-4/en --fonts site_src/fonts --storage-key lab04-lesson-speed --data lessons/part-4/width-check.json
# ... same for fr ...
$P $SK/scripts/check_lesson.py build/part-4/en/index.html build/part-4/fr/index.html --sheets build/part-4/check

# voices (unset LD_LIBRARY_PATH first; prefetch first if the cache is cold)
unset LD_LIBRARY_PATH
bash build/part-4/prefetch_all.sh     # EN (--repo <teacher clone>) + FR + ZH into .cache/voice
bash build/part-4/post_prefetch.sh    # voice_build x3 (cached) + words=exact assert + subs + final builds + check_lesson
bash build/part-4/complete_part4.sh   # players x3 + site rebuild + test_site.py + test_lab_site.py, server stopped
```
