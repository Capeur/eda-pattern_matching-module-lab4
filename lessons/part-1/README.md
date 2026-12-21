# Part 1 — One shape alone (slides 1–5)

Stage 5b lesson, scene `pattern` (lesson-animator v5.9). One storyboard drives EN, FR and ZH
(`en`/`fr`/`zh` on every text and anchor). Plan: `../../tools/lab04-notes/LESSON_PLANS.md` → "Part 1".

## Inputs

| Input | Value |
|---|---|
| Transcript EN | `eda-learning-lab04/courses/learn_pattern_matching/module01-05-single-layer-region/transcript.md` slides 1–5 (28 sentences) |
| Transcript FR | `i18n/fr/module01-05-single-layer-region/transcript.md` slides 1–5 (28 sentences) |
| Transcript ZH | `i18n/zh/module01-05-single-layer-region/transcript.md` slides 1–5 (28 sentences) |
| Data (`--data`) | `lessons/part-1/width-check.json` = `examples/width_check.py --json` run in the teacher clone's module folder (canonical `tiny_patterns.json`; rules carry `min_width` only, so the engine derives width markers only) |
| Voices | EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, ZH `zh-CN-YunxiNeural`, all `--rate=-4%` |
| Output | `docs/lessons/part-1/` (EN), `docs/fr/lessons/part-1/` (FR), `docs/zh/lessons/part-1/` (ZH) |

## Curriculum gates (CURRICULUM_MAP.md, Lab 04 row)

- **(a) Intro bridge from Lab 03:** spoken in slide 1, sentences 1–2 ("Lab 03 compared pairs of shapes
  for space. This lab looks at one shape alone.") — one sentence of reference, no Lab 03 widget rebuilt.
- **(b) Zero overlap:** width-only part. No `gap` timeline key, no `space` claim, no pair/projection
  re-teaching; the marker schema is not re-explained here (that is slide 21, Part 4). The bench's Pair
  mode is Lab 03's widget and is never used by this storyboard (engine default; Wish 1 in the plan).
- **(c) Handoff to Lab 05:** belongs to Part 5 (slide 30), not this part.
- **(d) N+1 ban:** no scanline events, no enclosure, no boolean ops, no `width` measurement key in this
  part (the verdict stays hidden until Part 2 answers the card); `edges` stands in for the w/h extents.

## Storyboard notes and deviations from LESSON_PLANS.md

1. **Timeline dim key.** The plan writes `{ "at": "slide:5", "dim": 0.25, "edges": [] }`. Read literally,
   `slide:5` is the *start* of slide 5 — the same instant as `@look` (the first word of slide 5), which
   would dim the D close-up that the same plan schedules on slide 5 (`@look` camera D, `@wide`/`@tall`
   edges). Implemented as `{ "at": "@pauseQ-0.4", "dim": 0.25, "edges": [] }`: the dim + edge clear land
   at the pause sentence (slide 5, sentence 28), keeping sentences 25–27 (the close-up) at full opacity.
   `@pauseQ` = first word of slide-5 sentence 28 (EN "Pause", FR "Pause", ZH "暂停").
2. **Bigq anchor.** The plan anchors the S5 `bigq` at `@thin` (the word "thin" in sentence 28). That
   leaves a window of ≈1 s before the closing card, under the checker's 2 s minimum-text rule. The bigq
   instead opens at `@pauseQ` (start of sentence 28, when the narration asks the question); its window
   `[ @pauseQ, slide:5:end+0.3 ]` is ≈3 s and ends exactly where the closing card's window begins.
3. **Mid-part card window + dim.** `questions[0]` pauses at `@square` (slide 4, sentence 22) as planned.
   Its card overlay window is `[@square, @square+2.6]` (≥ 2 s min-text) with `dim 0.25` from
   `@square-0.4` to `@square+2.6` (plan conventions: dim under every question card; dimmed layers are
   excluded from the collision test). The S4 headline/tags windows end at `@square` so no other text is
   up while the card is.
4. **Closing card window.** `question.at = slide:5:end+0.3` as planned; `pausing.tail = 3.0` so the card
   window `[slide:5:end+0.3, end]` lasts 2.7 s (≥ 2 s min-text).
5. **Card positions.** Question cards are CSS-centered (`.ov-question` spans the stage; the storyboard's
   x/y no longer offset them) — collision-free by construction: every other text sits in the top band
   (y ≤ ~29 %) while cards occupy the vertical centre, and the scene is dimmed under each card.
6. **Claims.** `{ "width": "D", "value": 1, "limit": 3 }` only, per the plan. The other spoken numbers
   (five, three, one, six, the per-layer limits 3/3/2) have no claim key in the v5.9 engine (Wish 4);
   `tools/lab04-notes/stage3_facts.py` checks them against the checker.
7. **ZH anchor `three`.** ZH uses `"3 层"` (not bare `"3"`): bare `"3"` would also match inside "03"
   of slide-2 sentence 7 ("第 03 实验") under substring matching.
8. **Term card languages.** EN keeps the plan's "Min width"; FR/ZH use their own transcripts'
   terminology ("Largeur minimale", "最小宽度") — the technical token `min_width` stays untranslated in
   the narration of all three languages.

## Checks (results, 2026-12-21)

- `build/check_anchors.py` (scratch, gitignored): all 16 anchors resolve to the planned sentence in EN, FR and ZH.
- Draft timing (silent) EN 84.2 s / FR 96.7 s → `check_lesson.py`: **0 errors, 0 warnings** both.
- Voices (edge-tts, `--rate=-4%`, `LD_LIBRARY_PATH` unset): EN 103.1 s / FR 111.5 s / ZH 116.3 s,
  **words=exact** for all three (216 / 222 / 229 word timings, every sentence carries words).
- ZH subs via `subs_build.py --against timing-en.json`: 28 sentences, lined up with the voice.
- Final pages `docs/lessons/part-1`, `docs/fr/lessons/part-1`, `docs/zh/lessons/part-1` (each with `--subs`
  for the other two languages) → `check_lesson.py` on all three: **0 errors, 0 warnings** (claims 1/1,
  pattern data 7/7 all equal, 2 checkpoints each; ZH CJK anchors resolve against the real edge-tts word
  boundaries exactly like Latin ones). Contact sheets looked at for all three languages.
- `build_player.py` EN/FR/ZH (titles from `i18n/strings.py part_titles`, `--storage-key lab04-lessons`,
  `--back ../index.html#lessons`, `--next-url ../tools/single-layer-region/index.html`), site rebuilt with
  `build_site.py --repo <teacher clone>`, served with `serve.py docs 8090`:
  `tools/test_site.py` **268 checks, 0 failed** (incl. the ZH player gates, part-1 auto-load, theme sync,
  subtitles menus, `pattern.dataDiffer = 0`, audio 200) and `tools/test_lab_site.py` **428 checks, 0 failed**.
  Server stopped afterwards. Not committed (user commits and pushes).

## edge-tts note (reusable for parts 2–5, fold into the skill at Stage 6)

The Bing speech endpoint intermittently rejects requests with `NoAudioReceived` (bursts of failures,
then success on retry after ~10 s; not content-specific, not a VPN stall). `voice_build.py`'s backoff
(3·attempt s) is too short for these bursts. Workaround used here: `build/part-1/prefetch_voice.py`
(scratch, gitignored) warms `.cache/voice` with the same cache key format as `voice_build.py`
(sha1(`voice|rate|text`)[:16], `.mp3` + `.json` words) using a 5 s gap and up to 15 tries with
5·attempt s backoff (capped 25 s); `voice_build.py` then runs entirely from cache. It also fails fast
if a sentence returns no word boundaries (so `words=exact` is never silently downgraded).

## Build commands (from the site repo root, `P=/home/capeur/eda-venv/bin/python`, `SK=~/.vibe/skills/lesson-animator`)

```bash
# drafts (silent)
$P $SK/scripts/draft_timing.py --transcript <EN transcript> --slides 1-5 --lang en --storyboard lessons/part-1/storyboard.json --repo <teacher clone> --out-audio build/part-1/draft-en.m4a --out-timing build/part-1/draft-timing-en.json
$P $SK/scripts/draft_timing.py --transcript i18n/fr/.../transcript.md --slides 1-5 --lang fr --storyboard lessons/part-1/storyboard.json --out-audio build/part-1/draft-fr.m4a --out-timing build/part-1/draft-timing-fr.json
$P $SK/scripts/build_lesson.py --storyboard lessons/part-1/storyboard.json --timing build/part-1/draft-timing-en.json --audio build/part-1/draft-en.m4a --lang en --out build/part-1/en --fonts site_src/fonts --storage-key lab04-lesson-speed --data lessons/part-1/width-check.json
# ... same for fr ...
$P $SK/scripts/check_lesson.py build/part-1/en/index.html build/part-1/fr/index.html --sheets build/part-1/check

# voices (unset LD_LIBRARY_PATH first)
unset LD_LIBRARY_PATH
$P $SK/scripts/voice_build.py --transcript <EN> --slides 1-5 --lang en --voice en-US-AndrewMultilingualNeural --rate=-4% --storyboard lessons/part-1/storyboard.json --repo <teacher clone> --workdir .cache/voice --out-audio build/part-1/lesson-en.m4a --out-timing build/part-1/timing-en.json
# ... fr (fr-FR-RemyMultilingualNeural, no --repo), zh (zh-CN-YunxiNeural, no --repo) ...
$P $SK/scripts/subs_build.py --transcript i18n/zh/.../transcript.md --slides 1-5 --lang zh --against build/part-1/timing-en.json --out build/part-1/subs-zh.json

# final pages
$P $SK/scripts/build_lesson.py ... --lang en --out docs/lessons/part-1    --subs fr=build/part-1/timing-fr.json --subs zh=build/part-1/subs-zh.json ...
$P $SK/scripts/build_lesson.py ... --lang fr --out docs/fr/lessons/part-1 --subs en=build/part-1/timing-en.json --subs zh=build/part-1/subs-zh.json ...
$P $SK/scripts/build_lesson.py ... --lang zh --out docs/zh/lessons/part-1 --subs en=build/part-1/timing-en.json --subs fr=build/part-1/timing-fr.json ...
$P $SK/scripts/check_lesson.py docs/lessons/part-1/index.html docs/fr/lessons/part-1/index.html docs/zh/lessons/part-1/index.html --sheets build/part-1/check-final
```
