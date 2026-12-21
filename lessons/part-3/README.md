# Part 3 — The comparison (slides 11–16)

Stage 5b lesson, scene `pattern` (lesson-animator v5.9). One storyboard drives EN, FR and ZH
(`en`/`fr`/`zh` on every text and anchor). Plan: `../../tools/lab04-notes/LESSON_PLANS.md` → "Part 3".

## Inputs

| Input | Value |
|---|---|
| Transcript EN | `eda-learning-lab04/courses/learn_pattern_matching/module01-05-single-layer-region/transcript.md` slides 11–16 (28 sentences) |
| Transcript FR | `i18n/fr/module01-05-single-layer-region/transcript.md` slides 11–16 (28 sentences) |
| Transcript ZH | `i18n/zh/module01-05-single-layer-region/transcript.md` slides 11–16 (28 sentences) |
| Data (`--data`) | `lessons/part-3/width-check.json` = `examples/width_check.py --json` run in the teacher clone's module folder (canonical `tiny_patterns.json`; rules carry `min_width` only, so the engine derives width markers only) — same file as Parts 1–2 |
| Voices | EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, ZH `zh-CN-YunxiNeural`, all `--rate=-4%` |
| Output | `docs/lessons/part-3/` (EN), `docs/fr/lessons/part-3/` (FR), `docs/zh/lessons/part-3/` (ZH) |

## Curriculum gates (CURRICULUM_MAP.md, Lab 04 row)

- **(a) Intro bridge from Lab 03:** spoken in Part 1 (slide 1); this part opens by *answering* Part 2's
  card ("Four.", slide 11) — the answer chain Part 1 → 2 → 3 → 4 → 5. No Lab 03 concept is re-taught.
- **(b) Zero overlap:** width-only part. No `gap` timeline key, no `space` claim, no pair/projection
  re-teaching; the marker schema is not re-explained here (that is slide 21, Part 4). The bench's Pair
  mode is Lab 03's widget and is never used by this storyboard (engine default; Wish 1 in the plan).
- **(c) Handoff to Lab 05:** belongs to Part 5 (slide 30), not this part.
- **(d) N+1 ban:** no scanline events, no enclosure, no boolean ops, no marker emit/count. The `markers`
  track stays at 0 all part (the D marker badge is Part 4's reveal); A's width *measurement* stays hidden
  (`width: "none"` at `@look16`) until Part 4 answers the closing card — only the width measurement
  overlay on B and V (this lab's own widget) is used.

## Storyboard notes and deviations from LESSON_PLANS.md

1. **Plan's three `camera: "chip"` keys dropped** (`@Four`, `@comparison`, `@strict`). `initial` already
   carries `camera: "chip"`, so the keys are visual no-ops; worse, `@Four` is the part's first word
   (~0.1–0.4 s in) and would trip the checker's cut-short-move warning against the initial camera track
   key at t = 0 (camera move 1.3 s). Same precedent as Part 2 deviation 1. The chip view holds from
   t = 0 to `@look14` regardless.
2. **Plan's `{ "at": "slide:16", "dim": 0.25, "hl": [] }` implemented as `@pauseQ-0.4`.** `slide:16` and
   `@look16` resolve to the same instant (first word of slide 16): dimming there would kill the A
   close-up the same plan schedules on slide 16 (`@look16` camera A, `hl ["A"]`) and race the `hl` key
   (cut-short warning, `hl` move 0.4 s). The dim + ring clear land at the pause sentence (slide 16,
   sentence 28), keeping sentences 26–27 (the close-up) at full opacity. Same as Part 1 deviation 1.
   `@pauseQ` = "Pause" / "Pause" / "暂停" (sentence 28).
3. **Bigq anchored at `@pauseQ`, not the plan's `@break`.** `@break` sits ~1–1.5 s before the slide end,
   leaving a bigq window under the checker's 2 s min-text rule. The bigq opens at the pause sentence
   (when the narration asks the question); its window `[@pauseQ, slide:16:end+0.3]` ends exactly where
   the closing card begins. Same as Part 1 deviation 2.
4. **Close-up headlines start after their camera move settles**: S14 headline from `@look14+1.4`, S15
   headline from `@via15+1.4` (plan: `slide:14` / `slide:15`). During the 1.3 s camera move, shape C
   sweeps under the top-left headline — the first FR draft warned `text 'B passe par l'égalité' covers
   node C` (17 % of C's area mid-move vs 1.1 % settled). Starting at +1.4 s (move = 1.3 s) removes the
   collision in every language's pacing; the move itself is the visual for the first sentence.
5. **S13 `stamp` "equality passes" not implemented as a `stamp` overlay.** The stamp's rotated bounding
   box (≈62 cqw wide × ≈31 % of stage height) cannot clear shape C in the chip camera (C occupies
   x 25–56 %, y 28–50 %) at any on-stage position, short of dimming the scene mid-explanation. Its
   verdict is carried by the S13 `eq` instead: `{3 = 3: pass@equal}` (EN) / `{3 = 3 : conforme@equal}`
   (FR) / `{3 = 3：通过@equal}` (ZH), top-right (x 62, y 3), window `[@equal, slide:14]` — clear of the
   top band and of the headline. Digit form keeps the FR eq on stage (word form would run off at x 62).
6. **S12 eq window `[@smaller12, slide:13]` stays up during the mid-part card.** Ending it at `@larger`
   would leave a < 2 s window in FR (≈1.9 s from "petit" to the next sentence). Positioned top-right
   (x 66, y 3) it is vertically clear of the centered card (checker-verified, 0 warnings); it shows only
   sentence 7's already-narrated rule (`thin < limit`), not the equality verdict the card asks about, so
   the v5.4 no-spoiler rule holds. Sentences 9–10 also keep the eq on screen.
7. **Mid-part card window `[@larger, @larger+2.6]` with dim bracket `[@larger-0.4 → 0.25, @larger+2.6 → 1]`**
   (Part 1's pattern; the plan gives the `at` but not the window). The S12 headline ends at `@larger` so
   no other text is up when the card opens.
8. **Anchors with `#0` and ZH-specific words.** `equal#0`/`égal#0`/`等于#0` (first occurrence; "Equality"/
   "égalité" would be the second), `via#0` (sentence 22, not the "via layer" of sentence 24), `limit#0`.
   ZH uses its own transcript's words: `via15` = "过孔" (sentence 22; sentence 24 says "VIA"),
   `smaller12` = "小于" (slide 12 has no "较小"), `equal`/`equality` = "等于"/"相等". All 12 anchors × 3
   languages verified with lessonlib's own matching (`build/part-3/check_anchors.py`, scratch,
   gitignored): every one resolves to the planned sentence.
9. **Claims.** The plan's three width claims only (`B` 3/3, `V` 2/2, `A` 4/3 — A's backs the closing card
   silently). The other spoken numbers (four, sixteen, eight, three, two) have no claim key in the v5.9
   engine (Wish 4); `tools/lab04-notes/stage3_facts.py` checks them against the checker.
10. **One mid-part checkpoint** (`questions[0]` at `@larger`, sentence 8, before S13's strictness reveal)
    per the plan — within the Stage 5b "1–2 mid-part Pause & Predict" range — plus the closing `question`
    at `slide:16:end+0.3`. Both cards carry `en`/`fr`/`zh` text, hint and every option label/reply;
    options carry `"correct"`; the closing card's options carry v5.7 `reaction.anim` (`pulse`/`shake` on
    `"A"`); the mid-part card has no reaction (no specific shape is judged), per the plan. Question cards
    are CSS-centered — collision-free by construction with the scene dimmed under each.
11. **ZH draft note.** The silent draft's CJK rate estimate makes sentence 28 ≈1.1 s, so the ZH *draft*
    page warns on the bigq window (1.37 s < 2 s min-text). Drafts were gated on EN/FR per the Stage 5b
    instruction; the real ZH voice runs 2.7–3.6 s per pause sentence (measured on Parts 1–2), and the
    final ZH page checks 0 errors / 0 warnings.

## Checks (results, 2026-12-21)

- `build/part-3/check_anchors.py` (scratch, gitignored): all 12 anchors resolve to the planned sentence
  in EN, FR and ZH (36/36).
- Draft timing (silent) EN 78.4 s / FR 88.1 s → `check_lesson.py`: **0 errors, 0 warnings** both
  (first FR run had 1 warning — deviation 4 — fixed by the +1.4 s headline starts; re-run clean).
  Contact sheets looked at for both.
- Voices (edge-tts, `--rate=-4%`, `LD_LIBRARY_PATH` unset): the `.cache/voice` cache was already warm
  for all 84 sentences (a previous run; `build/part-3/prefetch_all.sh` found 0 missing, 0 GAVE UP), so
  `voice_build.py` ran entirely from cache: EN 95.3 s / FR 103.2 s / ZH 102.0 s, **words=exact** for all
  three (194 / 204 / 163 word timings, every sentence carries words).
- ZH subs via `subs_build.py --against timing-en.json`: 28 sentences, lined up with the voice.
- Final pages `docs/lessons/part-3`, `docs/fr/lessons/part-3`, `docs/zh/lessons/part-3` (each with
  `--subs` for the other two languages) → `check_lesson.py` on all three: **0 errors, 0 warnings**
  (claims 3/3, pattern data 7/7 all equal, 2 checkpoints each — EN at 26.2 s / 92.2 s, FR 26.0 s /
  99.6 s, ZH 25.3 s / 98.4 s; ZH CJK anchors resolve against the real edge-tts word boundaries exactly
  like Latin ones). Contact sheets looked at for all three languages.
- `build_player.py` EN/FR/ZH (3 parts each, titles from `i18n/strings.py part_titles`,
  `--storage-key lab04-lessons`, `--back ../index.html#lessons`,
  `--next-url ../tools/single-layer-region/index.html`), site rebuilt with
  `build_site.py --repo <teacher clone>`, served with `serve.py docs 8090`:
  `tools/test_site.py` **316 checks, 0 failed** (incl. the ZH player gates — 108 zh checks — part-1
  auto-load, theme sync into the iframe, the language link carrying `#part-3`, per-part lesson gates for
  parts 1–3: `__lesson.errors` empty, `pattern.dataDiffer = 0`, subtitles menus, Sounds button, audio
  200) and `tools/test_lab_site.py` **428 checks, 0 failed**. Server stopped afterwards
  (verified: port 8090 closed, no serve.py process). Not committed (user commits and pushes).

## Known cosmetic issue (Stage 6 skill-improvement candidate)

The pattern scene's verdict-badge width formula (`text.length * 7.2 + 18` in `drawWidth`/`drawGap`/
`drawMarker`, `engine/lesson-engine.js`) underestimates CJK glyph width, so ZH badge text overflows its
rounded rect by a few px on each side (e.g. "min(w,h) = 3 · 最小线宽 3"). Identical in Part 2's shipped
ZH page — engine-level, not a Part 3 regression; the text stays fully on-stage and readable. Candidate
fix for lesson-animator: measure CJK glyphs wider (or use `getComputedTextLength()` after render).

## edge-tts note (same pipeline as Parts 1–2, reusable for parts 4–5)

`build/part-3/prefetch_all.sh` warms `.cache/voice` with `prefetch_voice.py` (copied from Part 2; same
cache key sha1(`voice|rate|text`)[:16], 5 s gap, up to 15 tries with 5·attempt s backoff capped 25 s,
fails fast on missing word boundaries) for EN/FR/ZH sequentially; `build/part-3/post_prefetch.sh` then
runs `voice_build.py` ×3 from cache, asserts `words=exact`, builds the ZH subs, builds the three final
pages with `--subs`, and runs `check_lesson.py` on all three. `build/part-3/complete_part3.sh` runs the
players ×3, the site rebuild and both test suites, and stops the server.

## Build commands (from the site repo root, `P=/home/capeur/eda-venv/bin/python`, `SK=~/.vibe/skills/lesson-animator`)

```bash
# drafts (silent)
$P $SK/scripts/draft_timing.py --transcript <EN transcript> --slides 11-16 --lang en --storyboard lessons/part-3/storyboard.json --repo <teacher clone> --out-audio build/part-3/draft-en.m4a --out-timing build/part-3/draft-timing-en.json
$P $SK/scripts/draft_timing.py --transcript i18n/fr/.../transcript.md --slides 11-16 --lang fr --storyboard lessons/part-3/storyboard.json --out-audio build/part-3/draft-fr.m4a --out-timing build/part-3/draft-timing-fr.json
$P $SK/scripts/build_lesson.py --storyboard lessons/part-3/storyboard.json --timing build/part-3/draft-timing-en.json --audio build/part-3/draft-en.m4a --lang en --out build/part-3/en --fonts site_src/fonts --storage-key lab04-lesson-speed --data lessons/part-3/width-check.json
# ... same for fr ...
$P $SK/scripts/check_lesson.py build/part-3/en/index.html build/part-3/fr/index.html --sheets build/part-3/check

# voices (unset LD_LIBRARY_PATH first; prefetch first if the cache is cold)
unset LD_LIBRARY_PATH
bash build/part-3/prefetch_all.sh     # EN (--repo <teacher clone>) + FR + ZH into .cache/voice
bash build/part-3/post_prefetch.sh    # voice_build x3 (cached) + words=exact assert + subs + final builds + check_lesson
bash build/part-3/complete_part3.sh   # players x3 + site rebuild + test_site.py + test_lab_site.py, server stopped
```
