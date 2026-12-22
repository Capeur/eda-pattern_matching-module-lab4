# What changed: Lab 04, single-layer region (width) — pattern matching

Module `courses/learn_pattern_matching/module01-05-single-layer-region` and tool
`platform/tools/single-layer-region` of [yongfu-li/eda-learning](https://github.com/yongfu-li/eda-learning),
upgraded in the teacher clone `eda-learning-lab04` (uncommitted, on `main`) and published by this site repo in
English, French and Chinese. Lab number: **Lab 04** (verified from the lab page crumb by `audit_lab.py`; never
inferred from the module number). The site is **lessons only**: no slide video and no deck — five animated
lessons, the browser lab, Track A, the quiz and the transcript. Every number below was printed by running code
on 2026-12-21 (checker, node, Playwright, the site tests, ffprobe on the built audio); the stage-by-stage
record is in `../../tools/lab04-notes/UPGRADE_NOTES.md`.

## Before and after

| | Before | After |
|---|---|---|
| Transcript | 11 sections, 191 words (~1.3 min), no hooks, no part structure | 30 slides in **5 parts**, 155 sentences (EN = FR = ZH in every slide), 1,168 spoken words, lint 0 problems; each part opens with a hook answering the previous part's card ("Yes." / "Four." / "No." / "Three.") and ends with a "Pause and guess"; Part 1 opens on the Lab 03 bridge, Part 5 closes on the Lab 05 handoff hook |
| EXAMPLES.md | 18 words, one vague pseudocode line (no strictness, no per-layer rule, no ordering) | The 8 exact written rules (thin = min(w,h); strict `<`, equality passes; per-layer lookup; no-rule layers skipped; marker schema; input shape order; value = thin, not area; integer-only coordinates), golden tables pasted from real runs, wrong-gallery table with measured FAIL counts |
| Quiz | 3 one-line items | 8 items, every answer recomputed by the checker on every run |
| Golden checker | none (`examples/` held only `tiny_patterns.json`) | `examples/width_check.py`: **81 PASS, 0 FAIL, 0 DELTA, 8 SKIP** (SKIPs: `common/patternutil.py` has no `thin`); `--vs-node` **97 PASS, 0 FAIL, 0 DELTA** (13 match probes identical JS-vs-Python + hardcoded STARTER/RULES/CHIP diffed against the JSON); 8 deliberately wrong implementations in `examples/wrong/` all FAIL with exit 1 |
| Example instances | 1 (`tiny_patterns.json`) | + 6 trap instances `examples/ex_*.json`, each flipping exactly one idea (equality passes · area pitfall · per-layer limit · no-rule layer · input order · limit flip), all carrying **min_width only** (N+1 ban) |
| Browser lab | 23 lines, 8 challenges, **8/8 auto-pass with zero learner edits** (Gate 0, empirical); N+1 widgets for Labs 03/05–10 injected by the shared framework | Rewritten as pure model + strings + UI on `createChallengeLab` (deliberately **not** `createInteractivePatternLab`): **10 challenges**, learner build artifact = the measurement log + the recorded marker list (click → measure → record), every check behind a `userActed` gate, **0/10 pass on load / Start / Reset / reveal**; 5 pedagogy widgets as pure views (min_width slider + flip badge, per-shape trace table, match replay stepper, live rule checklist, hatched forbidden zones) |
| Site | none | EN + FR + ZH GitHub Pages site, lessons only: 5 animated lessons (EN/FR/ZH voices, cross-language subtitles, one player per language), the browser lab in three languages (same-shape `STRINGS.en/.fr/.zh`, 0/N anti-gaming in every language), Track A (checker + example files), the 8-item quiz, the full transcript, Light/Dark theme toggle synced into the lab and the lesson player, and an `EN | FR | 中文` switcher on every shell, lab page and player (strict relative links, GitHub Pages subpath safe) |

## Concepts taught

1. **Region thinness is per-shape:** `thin = min(w, h)` — an intrinsic property of ONE shape, no pairs exist
   here (one-sentence contrast with Lab 03's pairwise space). Area is the wrong metric: a 1×100 shape has
   area 100 but thin 1 and violates.
2. **Strict comparison, equality passes:** a marker only when `thin < min_width[layer]`; `thin == limit`
   passes (B: 3 vs M1's 3; V: 2 vs VIA's 2).
3. **Per-layer rule lookup:** each shape is judged against its own layer's limit only; shapes on layers with
   no `min_width` rule are skipped.
4. **The width marker:** `{type:"width", layer, shapes:[id], value:thin, limit}` — same marker schema as
   Lab 03's space markers (one-sentence reference, never re-taught), emitted in input shape order; golden:
   exactly 1 marker on D (value 1 < limit 3).

## Files changed

### Teacher clone (only the two allowed folders; uncommitted on `main`, `git status` shows nothing else)

`courses/learn_pattern_matching/module01-05-single-layer-region/`
- Rewritten: `transcript.md` (30 slides, 5 parts), `EXAMPLES.md`, `quiz.json` (8 items), `CHECKLIST.md`,
  `README.md`.
- New: `assets/_demo.sh`, `examples/width_check.py`, `examples/ex_equal_limit.json`, `ex_area_pitfall.json`,
  `ex_per_layer.json`, `ex_no_rule.json`, `ex_input_order.json`, `ex_limit_flip.json`,
  `examples/wrong/` (8 wrong implementations).
- Media left untouched (teacher-owned, rule 4): `slides.pptx`, `slides.pdf`, `outline.yaml`, `video.mp4`,
  `audio/`, `frames/`, `assets/steps/*.png`; `examples/tiny_patterns.json` unchanged.
- `UPGRADE_NOTES.md` was removed from the module at Stage 6; it now lives at
  `../../tools/lab04-notes/UPGRADE_NOTES.md`.

`platform/tools/single-layer-region/`
- Rewritten: `index.html`, `single-layer-region.js` (UI).
- New: `single-layer-region-lab-model.js` (pure, no DOM), `single-layer-region-strings.js` (every UI word,
  EN + FR same-shape), `tests/{test_model_vs_checker.py, test_lab_playwright.py}`.

Not touched: `common/`, `platform/assets/*`, other modules, `courses/learn_pattern_matching/scripts/`,
`.cursor/skills/*`.

### This site repo

`build_site.py`, `site_src/` (page template, CSS, quiz script, self-hosted fonts, lab screenshots),
`i18n/strings.py` (EN + FR + ZH), `i18n/fr/` and `i18n/zh/` (transcript, EXAMPLES.md, quiz.json,
`single-layer-region-strings.js` copies, `lab_strings.py`),
`tools/{test_site.py, test_lab_site.py, check_sentences.py, strings_shape.mjs, capture_lab.py}`,
`lessons/part-1..5/` (one `storyboard.json` with EN + FR + ZH texts and anchors + `README.md` + checker
`--json` data per part), `build/part-1..5/` (voice-build artifacts, gitignored), `docs/` (the built site,
EN + `docs/fr/` + `docs/zh/`), `ai-workflow/README.md` (this record's companion). Outside every repo:
`../../tools/lab04-notes/` (Gate 0 audit + probes, `LESSON_PLANS.md`, `stage3_facts.py`, logs,
`UPGRADE_NOTES.md`).

## The five animated lessons

One interactive page per part (`docs/lessons/part-N/`, `docs/fr/lessons/part-N/`, `docs/zh/lessons/part-N/`)
plus one player listing all five per language (`docs/<lang>/lessons/index.html`), built with the
`lesson-animator` skill v5.9 **`pattern` scene**: layered rectangles on the chip floor, width-measurement
overlays with verdict badges, marker badges + counter, the width try-it bench, word-timed text, mid-part
Pause & Predict cards and a part-end "Pause and guess" card. One storyboard per part
(`lessons/part-N/storyboard.json`) drives EN, FR and ZH (every text and anchor carries a `zh` key; CJK
anchors resolve exactly like Latin ones). Every part replays the checker's `--json` data (`--data`, `rules`
scoped to **min_width only** — no `gap` key, no space claims, no Pair bench mode, per the N+1 ban) and the
engine's both-ways marker check passes (`window.__lesson.pattern.dataDiffer = 0` on every built page).

- Voices: **`en-US-AndrewMultilingualNeural`** (EN), **`fr-FR-RemyMultilingualNeural`** (FR) and
  **`zh-CN-YunxiNeural`** (ZH), all `--rate=-4%` (edge-tts, word-exact WordBoundary timings — `"words":
  "exact"` in the timing file of every part, all three languages; per-sentence cache in `.cache/voice/`).
  Every built page carries the other two languages as subtitle tracks.
- **Decision change recorded:** Stage 1 planned ZH as subtitles-only; the user asked for a ZH voice in
  Stage 5b Part 1, which overrides that decision (all ZH gates pass; the ZH transcript is still machine
  translation and needs a native reader before publishing).

## Part lengths (ffprobe on the built audio, Stage 6, 2026-12-21)

| Part | Title | Sentences | Slides | EN | FR | ZH |
|---|---|---|---|---|---|---|
| 1 | One shape alone | 28 | 1–5 | 103.1 s | 111.5 s | 116.3 s |
| 2 | Thin, not area | 27 | 6–10 | 97.9 s | 101.9 s | 104.9 s |
| 3 | The comparison | 28 | 11–16 | 95.3 s | 103.2 s | 102.0 s |
| 4 | Per-layer limits and the marker | 36 | 17–23 | 129.5 s | 146.6 s | 155.6 s |
| 5 | Your turn, and what comes next | 36 | 24–30 | 136.2 s | 154.7 s | 157.8 s |
| | **Total** | **155** | 30 | **562.0 s (~9.4 min)** | **617.8 s (~10.3 min)** | **636.7 s (~10.6 min)** |

## Challenges and how they were solved (Gate 0 findings, all closed)

- **Anti-gaming (upstream 8/8 auto-pass):** `setup()` only resets state — it never measures or records; no
  check reads a constant — challenges deep-equal the **learner-produced** measurement log AND recorded marker
  list against the model-computed golden; every check requires the `userActed` gate; checks are pure and
  never mutate (the tamper suite proves a mutating check is caught); no check indexes marker lists unguarded
  (empty lists never throw); 0/10 on load, Start, Reset and reveal asserted in both suites.
- **N+1 ban:** the tool does not import `interactive-pattern-lab.js` (the shared injector of other-lab
  buttons and the GOLDENS metrics line); its own UI exposes only Lab-04-owned widgets; lesson data and
  storyboards are width-only; grep evidence asserted in the model test.
- **Parity:** the lab model re-implements the checker's rules; the test proves 0 DELTA on all match/func
  tables + limit sweep + traces + replays + scans + checklists, recomputed in Python; 8/8 tampered models
  caught. The checker never trusts the shared GOLDENS constants (two are wrong — see Findings) and diffs the
  JS hardcoded constants against the JSON on every `--vs-node` run.
- **Float policy:** integer-only validation at checker input (rule 8); non-integer coordinates rejected with
  a clear error, exit 1.

## Tests

Stage 6 runs (2026-12-21; site served with `serve.py docs 8090` on 127.0.0.1, server stopped after, port
verified closed):

| Test | Command | Result |
|---|---|---|
| Sentences EN / FR / ZH | `tools/check_sentences.py` (runs first in the build) | 30 slides; EN 155, FR 155, ZH 155; same count in every slide; clean |
| Site build | `~/eda-venv/bin/python build_site.py --repo ../eda-learning-lab04` | built `docs/` (20.2 MB); lesson player yes ×3, lab screenshot yes ×3 |
| Site | `tools/test_site.py` | **352 checks, 0 failed** (en 108, fr 108, zh 120, static 16) — includes the players (5 of 5 parts per language, part-1 auto-load), the trilingual switcher on every shell/lab/player (hash kept, theme preserved), per lesson page × language: no console error, `errors` empty, `pattern.dataDiffer = 0`, subtitles menu (all three languages), audio 200, 0 external requests; static: same-shape en/fr/zh strings in every lab copy, per-language `DEFAULT_LANG`, normalized quiz ×3, no root-absolute href/src (GitHub Pages subpath) |
| Lab on the built site | `tools/test_lab_site.py` | **428 checks, 0 failed** across en/fr/zh (10 positives, anti-gaming negatives ×10 challenges × scenarios, widget purity, slider/trace/replay/checklist widgets, forbidden zones, 0 console errors) |
| Module checker (clone, re-run at Stage 6) | `~/eda-venv/bin/python -B examples/width_check.py` | **81 PASS, 0 FAIL, 0 DELTA, 8 SKIP** |
| Clone git status | `git status --porcelain` in `../eda-learning-lab04` | only the module dir and the tool dir changed (plus one ignored `__pycache__`); nothing committed |

Earlier stages (recorded in UPGRADE_NOTES.md): checker `--vs-node` 97 PASS 0 DELTA; 8 wrong implementations
all exit 1; `stage3_facts.py` 74 PASS (every spoken number recomputed); `lint_transcript.py` 0 problems; lab
`test_model_vs_checker.py` 240 PASS (incl. 8/8 tampers caught); clone `test_lab_playwright.py` 95 PASS;
`check_lesson.py` 0 errors / 0 warnings on all 15 built part pages (Stage 5b logs).

**Still to do by the user:** play a part in Firefox/Chrome, switch voice and subtitles mid-part, let the next
part start by itself, and have a native reader review the ZH transcript and ZH UI strings before publishing
(the ZH transcript carries the machine-translation notice).

## Findings for the teacher

1. **`common/solvers.py` GOLDENS constants are wrong:** `scan_events_m1: 12` (both the Python and JS
   functions return 6; JS GOLDENS says 6) and `interaction_pairs: 2` (both twins return exactly 1 pair
   `[A,V]`). `test_scanline`/`test_interactions` in `common/test_solvers.py` bypass the GOLDENS values, so
   the wrong constants pass unnoticed. Flagged for the Lab 05 and Lab 08 builds respectively.
2. **CURRICULUM_MAP Lab 08 row repeats "interaction_pairs 2"** — fix the map before the Lab 08 build.
3. **Key-set misalignment:** `interaction_pairs`, `region_enclosure_ok_m1`, `region_enclosure_fail_m2` exist
   in PY GOLDENS but not JS; `geometryStats` lacks areas/widths/heights in JS. Waived for Lab 04 (those keys
   belong to Labs 02/07/08); the Lab 04 parity harness asserts 0 DELTA on Lab-04-owned outputs only.
4. **`common/patternutil.py`:** `projects_overlap_x` tests Y-interval overlap (misleading name — replicate
   semantics, not the name); `int()` truncation of float coordinates undocumented (the Lab 04 checker
   validates integer-only input instead; dropping `int()` is a `common/` edit).
5. **`platform/assets/pattern-matching-core.js`** hardcodes STARTER/RULES/CHIP/GOLDENS and never reads
   `tiny_patterns.json`; any future JSON edit silently diverges the JS twin (currently value-identical,
   guarded by the checker's `--vs-node`).
6. **`platform/assets/interactive-pattern-lab.js`** injects other-lab widgets (space matching, scanline,
   enclosure, interactions, boolean, engine) and the engine GOLDENS metrics line into every page that uses
   it. Shared-file fix belongs to the teacher; Lab 04 works around it by not importing it (built directly on
   `createChallengeLab` + `pattern-matching-core.js`).
7. **Never run `courses/learn_pattern_matching/scripts/enrich_transcripts.py` or `scaffold_course.py`** on an
   upgraded module: they rewrite transcripts/README/quiz with wrong claims.
8. **The module's old slides/audio/video/frames/steps no longer match the rebuilt transcript**
   (lessons-only decision); they are left untouched in the clone per rule 4 and are not copied to the site.
9. **The ZH transcript and ZH strings are machine translation**; a native reader must review them before
   publishing.
10. **Skill-script mismatch** (Step 7 fold-in candidate): `audit_lab.py` reads quiz.json's `items` key while
    the course writes `questions`. Also from Stage 5b: edge-tts rejects requests with `NoAudioReceived` in
    bursts — a patient prefetch script (`build/part-1/prefetch_voice.py`, gitignored) warmed the voice cache;
    worth folding into the lesson-animator skill. Known cosmetic: a CJK badge-width issue at engine level
    (same as Lab 03), documented in the part READMEs.

## Rebuild and verify

```bash
# from this repo
P=/home/capeur/eda-venv/bin/python
$P build_site.py --repo ../eda-learning-lab04          # sentence check runs first; stops on a mismatch
$P /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090 &   # Range-capable server, 127.0.0.1
$P tools/test_site.py && $P tools/test_lab_site.py     # read BOTH language lines of each
kill %1                                                # stop serve.py
```

GitHub Pages (when the user commits and pushes): branch `main`, folder `/docs`.

## 2026-12-21 (late) — lesson-animator v5.9.1 rollout: "last question jumps to the next video" fix

**Root cause** (reproduced with Playwright before fixing — on eda-pattern_matching-module-lab3,
eda-detailed-routing-lesson03 and eda-congestion-module-lab6, non-final Part 1, wrong and right
branches; the same regression gate fails pre-patch on every affected engine generation): the
all-parts player armed its next-part countdown on the engine's `answered` postMessage — sent at the
instant an answer is validated — and the `play` handler deliberately kept that countdown
(`if (armedBy !== "answered") cancel()`). With auto-resume (v5.4+) and adaptive reaction clips (v5.7+)
the main audio stays paused through the reaction, so the fixed 7 s countdown fired `load(cur+1)`
mid-reaction / mid-tail, cutting the remaining video and skipping to the next part. Secondary defect:
the engine's `play()` restarted the part from 0 whenever `au.ended || currentTime >= DUR - 0.05`, so an
automatic resume landing at/after EOF replayed the whole part instead of finishing.

**Fix applied** (zero TTS — no `.m4a`, timing or storyboard file touched; patched with
`tools/patch_last_question.py`, count-verified and idempotent):
- player `index.html`: `answered` is informational only — the next-part countdown arms **only** on the
  lesson's genuine `ended`; any `play` (including an explicit replay) cancels a pending countdown.
- engine `lesson-engine.js` (auto-resume engines): `play(fromTimer)` — automatic resumes (answer 2.5 s
  timer, reaction-end + 0.6 s beat, 9 s safety) pass `fromTimer=true` and never restart the part or
  skip past EOF (`au.ended && fromTimer` → dismiss the card only); only explicit user replays
  (transport Play / Space / Continue / chapter) restart from 0.
- freeze-flow engines (v5.1/v5.2, manual resume): player-only fix with the same unified guard —
  `answered` never arms (a mid-card timer must never navigate), `play` cancels; the genuine `ended`
  still arms the designed auto-advance and the manual prev/next part buttons remain.

**Files changed in this repo**: docs/{,fr,zh}/lessons/lesson-engine.js + index.html (6 files) (engine flow: auto (v5.9 → v5.9.1)).

**Verification** — new mandatory Gate 5 regression gate
`~/.vibe/skills/auto-lab/scripts/test_last_question.py` (non-final Part 1, LAST Pause & Predict
question, wrong AND right answer branches; asserts no navigation before the genuine `ended`, countdown
never armed early, reaction clip plays to ~full duration and completes before the main resumes, tail
plays without EOF overshoot or restart-from-0, and the designed auto-advance still fires after genuine
`ended`):

- `eda-pattern_matching-module-lab4 EN`: **PASS**
- `eda-pattern_matching-module-lab4 FR`: **PASS**
- `eda-pattern_matching-module-lab4 ZH`: **PASS**
- `eda-pattern_matching-module-lab4 mobile`: **PASS**
- `eda-pattern_matching-module-lab4 subpath`: **PASS**

Skills commits: lesson-animator v5.9.1 fix `acf32e79db2e8d88f99ab22e4e63369bb2557393`; auto-lab Gate 5 regression gate `a5e57d265c1ebfcfd3499cc97e445115284da40d`.

---

## Mobile-First UI/UX Upgrade (2026-12-22)

UI/HTML/CSS/JS only. **Zero TTS regeneration** — no `.m4a` or timing files touched. Teacher clone untouched.

### Audit findings (Playwright, 390x844 portrait + 844x390 landscape, Light+Dark, EN/FR/ZH)

- **Shell horizontal overflow (Lab3 only):** 88px at 390x844 portrait, all languages/themes.
  Root cause: inline `<code>` elements with long shell commands in the "Implement" section
  (rendered markdown) did not wrap — `overflow-wrap: break-word` was missing on `.md code`.
- **Shell header:** nav links + EN|FR|中文 pill + theme toggle crammed at ≤640px (all repos).
- **Lab touch targets:** action buttons (Start/Check/etc.) were ~36px — below the 44px minimum.
- **Lab canvas:** constrained by panel padding, not full-bleed on phones.
- **Lab stack breakpoint:** `.tool-layout.split-wide` switched at 860px — too late for phones.

### Fixes applied

| Surface | Fix | File |
|---|---|---|
| Shell | `overflow-wrap: break-word` on `.md code`; `max-width:100%` + `overflow-x:auto` on `.md pre`/.md table | `site_src/page.css` |
| Shell | `overflow-x: hidden` on `html, body` (safety net) | `site_src/page.css` |
| Shell | Compact header at ≤640px: `flex-direction: column`, `position: static`, tightened padding | `site_src/page.css` |
| Shell | CJK badge fix: `min-width: 2.6rem` + symmetric padding on `a[hreflang="zh"]` | `site_src/page.css` |
| Shell | ≥44px touch targets on all interactive elements at ≤640px | `site_src/page.css` |
| Shell | `touch-action: manipulation` on buttons/links | `site_src/page.css` |
| Shell | Dynamic iframe auto-height: ResizeObserver on `contentDocument` + `resize` + `orientationchange` + `visualViewport` | `site_src/index.html.tmpl` |
| Shell | Landscape phone (`max-width:900px` and `max-height:500px`) media query | `site_src/page.css` |
| Lab | Single-column stack at ≤980px (was 860px for `.split-wide`) | `site_src/lab-mobile.css` |
| Lab | Full-bleed fluid canvas: `width:100%`, `aspect-ratio:24/16`, `touch-action: manipulation` | `site_src/lab-mobile.css` |
| Lab | ≥44px touch targets on `.btn`, `.tool-actions .btn`, `select` | `site_src/lab-mobile.css` |
| Lab | Compact challenge panel + collapsible starter note on phones | `site_src/lab-mobile.css` |
| Lab | Scrollable metrics readout (`max-height:40vh`) | `site_src/lab-mobile.css` |
| Lab | Compact lab header at ≤640px | `site_src/lab-mobile.css` |
| Lab | CJK badge fix in lab header nav | `site_src/lab-mobile.css` |
| Build | `build_site.py` injects `site_src/lab-mobile.css` into every built lab page (reproducible) | `build_site.py` |

### Verification (all green)

- `tools/test_site.py`: **352 checks, 0 failed**
- `tools/test_lab_site.py`: **428 checks, 0 failed**
- `check_lesson.py`: 15/15 lesson pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `test_last_question.py`: **PASS** × 3 (EN, FR `--prefix fr/`, ZH `--prefix zh/`)
- Mobile audit (390x844 + 844x390, Light+Dark, EN/FR/ZH): **0 horizontal overflow** on shell, player, lab
- Subpath switcher gate: **PASS** (included in test_site.py)
- WCAG contrast: **PASS** (included in test_site.py geo probes)

### Step 7 (skill feedback loop)

Folded back into `~/.vibe/skills/` at commit `551d7ef0961e49d98985356048d66bddca4ffa17`:
- `lesson-animator/reference/mobile-ui-reference.css` — 8 documented bug classes with proven fixes
- `auto-lab/scripts/mobile_audit.py` + `find_overflow.py` — reusable Playwright audit scripts
- `auto-lab/SKILL.md` — standing rules §7 updated; Gate 5 gained mandatory 844x390 landscape pass
- `lesson-animator/CHANGELOG.md` — 5.9.3 entry (reference-only, engine unchanged at 5.9.1)

---

## Mobile Video Player Layout Fix (2026-12-22) — lesson-animator v5.10.0

UI/HTML/CSS/JS only. **Zero TTS regeneration** — zero `.m4a` or timing files modified (verified via `git status`).
Rebuilt from cached audio + timings via `build_lesson.py` + `build_player.py` + `build_site.py`.

### Problems fixed (proven at 390x844 on real phone viewports)

1. **Stage too small (~50–76% of viewport width)** — stacked horizontal padding/borders across
   site shell `.lessons-card` → `player.html` `body`/`.pl-wrap` → lesson part `body`/`.wrap`
   (including the v5.4 `html.embedded .wrap { padding: 14px 16px 6px; }` rule) → `.player` card
   (1px border + 14px radius) squeezed the 16:9 stage.
2. **Control bar clipped off the right edge** — the v5.8 ≤640px layout used
   `grid-template-areas: "scrub scrub" "play opts"` with the 44px play button in a left column,
   squeezing `.opts` so the 1.5× speed button, subtitles dropdown and volume slider were cut off.
   Transport height was 283px.
3. **No fullscreen button** — phone users had no way to enlarge the stage.

### Fixes (lesson-animator v5.10.0 engine + repo shell CSS)

| Surface | Fix |
|---|---|
| `engine/lesson.css` | Full-bleed at ≤640px: `body` padding 0, `.wrap` max-width 100%, `.player` border 0 + radius 0. Override `html.embedded .wrap` padding at END of file (specificity: v5.4 rule comes later). |
| `engine/lesson.css` | Compact 2-row control bar: flat grid (`.time` out of `.scrub`, `.seg` out of `.opts`). Mobile areas: `"scrub scrub scrub scrub"` / `"play time seg fs"` / `"opts opts opts opts"`. Hide 1.25×/1.75× speed buttons on phones. Compact sizing: 12.5px font, 6px 10px padding, 38px min-height, `min-width: 0`. |
| `engine/lesson.css` | Captions tightened: 15px font, 8px 10px padding, min-height 2.8em. |
| `engine/lesson-engine.js` | Transport HTML flattened; new `.fsbtn` fullscreen button (Fullscreen API + webkit fallback + `fullscreenchange` sync); new I18N key `fullscreen` (en/fr/zh). |
| `engine/player.html` | At ≤640px when embedded: `body`/`.pl-wrap` padding 0; `.pl-top`/`.pl-parts`/`.pl-bar` get 6px side margin. |
| `site_src/page.css` | Full-bleed lessons section at ≤640px: `#lessons .wrap-wide` padding 4px, `.lessons-card` padding 0 + no side borders. |

### Measured results (390x844 portrait, embedded via site shell)

| Metric | Before | After |
|---|---|---|
| Stage width | ~297px (76% of 390px) | **382px (98% of 390px, 100% of iframe)** |
| Transport height | 283px | **155px** |
| Clipped controls | speed/subtitles/volume cut off | **0 clipped** |
| Player border/radius | 1px / 14px | **0px / 0px** |
| Fullscreen button | none | **⛶ present** |

### Verification (all green)

- `check_lesson.py`: 15/15 part pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `tools/test_site.py`: see per-repo counts in commit message
- `tools/test_lab_site.py`: see per-repo counts in commit message
- `test_last_question.py`: **PASS** × 3 (EN, FR, ZH)
- Upgraded `mobile_audit.py` (inside-iframe assertions): **72 checks, 0 failed** per repo —
  stage ≥85% of viewport, zero clipped controls, fullscreen button present, fresh screenshots

### Step 7 (skill feedback loop)

Folded into `~/.vibe/skills/` at commits `28f2f3f` (v5.10.0 engine) + `b2530b2d69af18141aafbe57bfea5890eb1d5f04` (specificity fix):
- `lesson-animator/engine/lesson.css` + `lesson-engine.js` + `player.html` — v5.10.0 engine
- `lesson-animator/CHANGELOG.md` — 5.10.0 entry
- `auto-lab/scripts/mobile_audit.py` — inside-iframe stage-width + clipped-controls assertions
- `auto-lab/SKILL.md` — Gate 5 mandatory inside-iframe player assertions
