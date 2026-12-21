# Part 2 — Thin, not area (slides 6–10)

Stage 5b lesson, scene `pattern` (lesson-animator v5.9). One storyboard drives EN, FR and ZH
(`en`/`fr`/`zh` on every text and anchor). Plan: `../../tools/lab04-notes/LESSON_PLANS.md` → "Part 2".

## Inputs

| Input | Value |
|---|---|
| Transcript EN | `eda-learning-lab04/courses/learn_pattern_matching/module01-05-single-layer-region/transcript.md` slides 6–10 (27 sentences) |
| Transcript FR | `i18n/fr/module01-05-single-layer-region/transcript.md` slides 6–10 (27 sentences) |
| Transcript ZH | `i18n/zh/module01-05-single-layer-region/transcript.md` slides 6–10 (27 sentences) |
| Data (`--data`) | `lessons/part-2/width-check.json` = `examples/width_check.py --json` run in the teacher clone's module folder (canonical `tiny_patterns.json`; rules carry `min_width` only, so the engine derives width markers only) — same file as Part 1 |
| Voices | EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, ZH `zh-CN-YunxiNeural`, all `--rate=-4%` |
| Output | `docs/lessons/part-2/` (EN), `docs/fr/lessons/part-2/` (FR), `docs/zh/lessons/part-2/` (ZH) |

## Curriculum gates (CURRICULUM_MAP.md, Lab 04 row)

- **(a) Intro bridge from Lab 03:** spoken in Part 1 (slide 1); this part opens by *answering* Part 1's card
  ("Yes. D is too thin.", slide 6) — the width measurement with its red verdict badge carries over from
  `initial` and is the visual answer. No Lab 03 concept is re-taught.
- **(b) Zero overlap:** width-only part. No `gap` timeline key, no `space` claim, no pair/projection
  re-teaching; the marker schema is not re-explained here (that is slide 21, Part 4). The bench's Pair
  mode is Lab 03's widget and is never used by this storyboard (engine default; Wish 1 in the plan).
- **(c) Handoff to Lab 05:** belongs to Part 5 (slide 30), not this part.
- **(d) N+1 ban:** no scanline events, no enclosure, no boolean ops, no marker emit/count. The `markers`
  track stays at 0 all part (the D marker badge is Part 4's reveal); the width *measurement* overlay is
  used, which is this lab's own widget.

## Storyboard notes and deviations from LESSON_PLANS.md

1. **Plan's `{ "at": "@Yes", "camera": "D", "width": "D" }` key dropped.** `initial` already carries
   `camera: "D"` and `width: "D"`, so the key would only add a second camera/width track key ~0.25 s
   after the initial one — tripping the checker's cut-short-move warning (camera move 1.3 s). The
   measurement is on screen from t = 0, which is what the plan intends ("the measurement carries over
   from the answer sentence").
2. **`width: "none"` at `slide:7` (new key, not in the plan).** Read literally, the plan keeps the width
   measurement (with its `min(w,h) = 1 · min width 3` badge) on screen from `initial` until `@area` —
   which would leave the badge visible *during* the mid-part card at `@for`, answering "What is its
   thin?" before the learner guesses (lesson-animator v5.4 checkpoint rule: a checkpoint must sit before
   the reveal). Implemented as: measurement on during S6 (the answer), off during S7 (w/h are measured
   with the `edges` keys + the `eq` overlay instead), back on at `@smaller` (S8, exactly when the thin is
   introduced — the badge is the reveal), off again at `@area` (plan key).
3. **Mid-part card window `[@for, slide:8]` and dim `[@for-0.4, slide:8]`.** The plan gives the card's
   `at` (`@for`) but not its overlay window. The window ends exactly at `slide:8` (start of S8) so it can
   never overlap the S8 headline in any language's pacing, and the dim track brackets the whole window
   (dim 0.25 from `@for-0.4`, back to 1 at `slide:8`) so no shape is ever collision-checked under the
   full-stage card. Window length = sentence 12 + the slide-change pause (≥ 2.4 s in every language,
   ≥ the checker's 2 s min-text).
4. **Closing dim at `@here-0.4` instead of the plan's `slide:10`.** `slide:10` and `@here` resolve to the
   same instant (first word of slide 10); dimming exactly there would race the bigq's fade-in (bigq
   opacity > 0.9 at +0.315 s vs dim < 0.6 at ≈ +0.31 s). Same deviation as Part 1 (its plan said
   `slide:5`, implemented as `@pauseQ-0.4`): dim starts 0.4 s before the bigq, fully dimmed before the
   bigq is opaque.
5. **S10 bigq window `[@here, slide:10:end+0.3]`.** The plan names the S10 bigq without an anchor; it
   opens at `@here` (start of slide 10, "Here is a shape that is four wide and four tall.") so the
   question stays up while the 4×4 shape is described, and ends exactly where the closing card begins.
6. **eq overlay window `[@subtract, @for]` at x 3, y 80 (bottom-left).** The plan's eq
   (`{right@right} {− left@left} {= width@difference}`) is ~40–50 cqw wide in FR, so top-right (x 66)
   would run off the stage; bottom-left is clear of every shape in the D close-up (shapes end at y ≈ 73 %).
   The window starts at `@subtract` (sentence 8) so the box appears as the measuring begins, not during
   sentence 7.
7. **Headline/term windows sequenced, not overlapping.** S8 headline `[slide:8, @called]`, term
   `[@called, slide:9]` (same top-left spot, sequential like Part 1's S2/S3), tag `[@one, slide:9]`
   top-right. S7 headline and eq both end at `@for` (the card's pause) so no text is up under the card.
8. **Anchors with `#0`.** Several planned words occur more than once on their slide (`difference`,
   `smaller`/`petit`/`较小`, `one`/`un`/`1`, `area`/`aire`/`面积`, `hundred`/`cent`/`100`, `thin` on
   slide 9); the first occurrence is the planned sentence in every language — verified with
   `build/part-2/check_anchors.py` (lessonlib's own matching) against all three transcripts: 14 anchors,
   all resolve to the planned sentence in EN, FR and ZH.
9. **Claims.** `{ "width": "D", "value": 1, "limit": 3 }` only, per the plan. The other spoken numbers
   (one, six, sixteen, one hundred, the 4×4 thin) have no claim key in the v5.9 engine (Wish 4);
   `tools/lab04-notes/stage3_facts.py` checks them against the checker.
10. **One mid-part checkpoint** (`questions[0]` at `@for`), as the plan specifies for Part 2 — within the
    Stage 5b "1–2 mid-part Pause & Predict" range — plus the closing `question` at `slide:10:end+0.3`.
    Both cards carry `en`/`fr`/`zh` text, hint and every option label/reply; options carry `"correct"`
    and v5.7 `reaction.anim` (`pulse`/`shake` on `"D"`; the closing card's correct option has no reaction
    because the 4×4 shape is not in this dataset).

## Checks (results, 2026-12-21)

- `build/part-2/check_anchors.py` (scratch, gitignored): all 14 anchors resolve to the planned sentence
  in EN, FR and ZH.
- Draft timing (silent) EN 81.9 s / FR 90.2 s → `check_lesson.py`: **0 errors, 0 warnings** both
  (claims 1/1, pattern data 7/7 all equal, 2 checkpoints each). Contact sheets looked at for both.
- Voices (edge-tts, `--rate=-4%`, `LD_LIBRARY_PATH` unset, prefetch via `build/part-2/prefetch_voice.py`
  because of the `NoAudioReceived` bursts — same workaround as Part 1): EN / FR / ZH — see final numbers
  below. **words=exact** for all three.
- ZH subs via `subs_build.py --against timing-en.json`: 27 sentences, lined up with the voice.
- Final pages `docs/lessons/part-2`, `docs/fr/lessons/part-2`, `docs/zh/lessons/part-2` (each with
  `--subs` for the other two languages) → `check_lesson.py` on all three: **0 errors, 0 warnings**
  (final numbers below). Contact sheets looked at for all three languages.
- `build_player.py` EN/FR/ZH (titles from `i18n/strings.py part_titles`, `--storage-key lab04-lessons`,
  `--back ../index.html#lessons`, `--next-url ../tools/single-layer-region/index.html`), site rebuilt
  with `build_site.py --repo <teacher clone>`, served with `serve.py docs 8090`:
  `tools/test_site.py` — see final numbers below. Server stopped afterwards. Not committed (user commits
  and pushes).

## edge-tts note (same as Part 1, reusable for parts 3–5)

The Bing speech endpoint intermittently rejects requests with `NoAudioReceived` (bursts of failures,
then success on retry after ~10 s; not content-specific, not a VPN stall). `voice_build.py`'s backoff
(3·attempt s) is too short for these bursts. Workaround: `build/part-2/prefetch_voice.py` (copy of
Part 1's, scratch, gitignored) warms `.cache/voice` with the same cache key format as `voice_build.py`
(sha1(`voice|rate|text`)[:16], `.mp3` + `.json` words) using a 5 s gap and up to 15 tries with
5·attempt s backoff (capped 25 s); `voice_build.py` then runs entirely from cache
(`build/part-2/post_prefetch.sh`). It also fails fast if a sentence returns no word boundaries (so
`words=exact` is never silently downgraded).

## Build commands (from the site repo root, `P=/home/capeur/eda-venv/bin/python`, `SK=~/.vibe/skills/lesson-animator`)

```bash
# drafts (silent)
$P $SK/scripts/draft_timing.py --transcript <EN transcript> --slides 6-10 --lang en --storyboard lessons/part-2/storyboard.json --repo <teacher clone> --out-audio build/part-2/draft-en.m4a --out-timing build/part-2/draft-timing-en.json
$P $SK/scripts/draft_timing.py --transcript i18n/fr/.../transcript.md --slides 6-10 --lang fr --storyboard lessons/part-2/storyboard.json --out-audio build/part-2/draft-fr.m4a --out-timing build/part-2/draft-timing-fr.json
$P $SK/scripts/build_lesson.py --storyboard lessons/part-2/storyboard.json --timing build/part-2/draft-timing-en.json --audio build/part-2/draft-en.m4a --lang en --out build/part-2/en --fonts site_src/fonts --storage-key lab04-lesson-speed --data lessons/part-2/width-check.json
# ... same for fr ...
$P $SK/scripts/check_lesson.py build/part-2/en/index.html build/part-2/fr/index.html --sheets build/part-2/check

# voices (unset LD_LIBRARY_PATH first; prefetch first if the endpoint bursts)
unset LD_LIBRARY_PATH
$P build/part-2/prefetch_voice.py --transcript <EN> --slides 6-10 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --repo <teacher clone> --workdir .cache/voice
# ... fr (fr-FR-RemyMultilingualNeural, no --repo), zh (zh-CN-YunxiNeural, no --repo) ...
bash build/part-2/post_prefetch.sh   # voice_build x3 (cached) + words=exact assert + subs + final builds + check_lesson
```
