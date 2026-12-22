# HOW_IT_WAS_MADE — eda-pattern_matching-module-lab4 (learn_pattern_matching Lab 04, single-layer region / min-width)

Built 2026-12-21 by the auto-lab pipeline (Full-Auto) for course `learn_pattern_matching`,
module `module01-05-single-layer-region`, tool `single-layer-region`, Lab 04 (website crumb
`data-lab-crumb` verified), scene `pattern` (lesson-animator v5.9). Second lesson of the joint
Lab 03+04 run (issue yongfu-li/eda-learning#87), built after Lab 03 was fully published, per the
multi-lesson sequential rule. Teacher clone `eda-learning-lab04` was never committed or pushed.

## 1. Skill & Engine Provenance

- `~/.vibe/skills` git commit at publish time: **`583df12a12915394097adba9f13c585e1a2843d8`**
  (this lab's Step 7 commit; parent `e3e0e13` Lab 03 Step 7, `1c7c546` lesson-animator 5.9
  pattern scene, `792a0d0` SKILL.md description fix).
- auto-lab gate version: standing gates 2026-12-15 + 2026-12-21 pre-flight checks + ZH-native
  runner (Stage 5 builds `docs/zh/` shell + ZH lab strings + EN|FR|中文 switcher + ZH test
  checks; Stage 5b builds ZH voice + ZH lesson pages + ZH player) — see
  `~/.vibe/skills/auto-lab/SKILL.md` "Pre-flight checks".
- lesson-animator **`VERSION = "5.9"`**, scene `pattern` (commit `1c7c546`).
- Voices: Edge TTS `en-US-AndrewMultilingualNeural` / `fr-FR-RemyMultilingualNeural` /
  `zh-CN-YunxiNeural`, all at `--rate=-4%`, word-exact WordBoundary timings, resumable
  per-sentence cache (site repo `.cache/voice/`); EN/FR/ZH transcripts sentence-matched
  (155 sentences each, verified per slide by `tools/check_sentences.py`).
- Curriculum boundaries: `tools/pattern_matching-synthesis/CURRICULUM_MAP.md` (combined Gate 0
  map for the joint run; Lab 04 row: owns per-shape `min(w,h)` vs `min_width`, width markers,
  the area pitfall, per-layer limits; N−1 bridge from Lab 03's space markers; handoff hook to
  Lab 05's scanline events; must not re-teach Lab 03 pair logic or ship its widgets).

## 2. Phase-1 Audit Findings (Gate 0 — read-only, 2026-12-21)

Full report: `tools/lab04-notes/GATE0_AUDIT.md` (joint Lab 03+04 audit; evidence
`tools/lab03-notes/GATE0_PARITY_DUMPS/`; harness now at
`~/.vibe/skills/auto-lab/scripts/gate0-harness/`).

- **Parity:** 0 DELTA on canonical match outputs (shared core with Lab 03); 7 DELTAs total,
  same set as Lab 03 (PY `GOLDENS.scan_events_m1=12` wrong — function returns 6; JS GOLDENS
  missing `interaction_pairs`, `region_enclosure_ok_m1/fail_m2`; JS `geometryStats` missing
  `areas/widths/heights`; 2 float value DELTAs from Python `int()` truncation — latent, canonical
  JSON is integer-only; Stage 2 decided integer-only input). All integer edge probes identical
  (touching gap 0 violates; strict projection overlap; equality at limit passes; `[left,right]`
  ordering; input pair order; cross-layer never pairs).
- **Anti-gaming (upstream `single-layer-region` tool): 8/8 challenges auto-passed** with zero
  genuine learner edits (Start+Check and click-through; load-only 0/8 — Check disabled until
  Start). Confirmed loopholes: `setup()` runs `api.matchWidth()` for the learner; the `golden`
  challenge tests only a GOLDENS constant; the `sel` challenge's `check()` CALLS
  `api.setSelected("D")` (state-mutating check); unguarded `getMarkers()[0]` crashes.
- **Boundary leaks:** the upstream Lab 04 tool duplicated Lab 03's owned `Match space` action
  (pair/projection-overlap widget) — removed in the rebuild; width-only scope enforced
  (no `gap` key, no Pair bench mode, no space claims anywhere).
- **Closure (verified by tests):** Stage 4 measured **0/10 auto-pass** on load/Start/Reset/
  Reveal/Reveal+edit (vs 8/8 upstream); 8/8 tampered models caught; N+1 ban grep clean on all
  four tool files; `test_model_vs_checker.py` 240 PASS 0 FAIL (0 DELTA vs the checker on all
  tables/sweeps/traces/scans); `test_lab_playwright.py` 95 PASS 0 FAIL.

## 3. Build Pipeline (exact commands)

All stages ran as fresh `vibe --workdir <dir> --auto-approve --max-turns 150 -p <prompt>`
sessions launched by `tools/run_lab.sh` (logs in `tools/lab04-notes/logs/`):

```
cd ~/Documents/3A/SJTU/VLSI_Mort/test2/tools
MAX_TURNS=150 ./run_lab.sh --course learn_pattern_matching \
  --module module01-05-single-layer-region --tool single-layer-region --lab 04 --scene pattern
# stages 1-5 + 5b part 1 in one run; then per-part resumes after the outage (see below):
MAX_TURNS=150 ./run_lab.sh ... --stage 5b --part 3   # (then --part 4, --part 5, --stage 6)
```

- **Gate 0:** joint read-only audit (lab-engineer subagent) with the reusable harness
  (`probe_core.mjs`/`probe_core.py`/`diff_dumps.py`/`antigame_probe.py`).
- **Stage 1:** `lab-upgrade/scripts/audit_lab.py` + `lint_transcript.py`, golden cross-checks vs
  `platform/assets/pattern-matching-core.js` → module `UPGRADE_NOTES.md`.
- **Stage 2:** `examples/width_check.py` (exact rules; `--show`, `--impl`, `--vs-node`, `--json`
  emitting the pattern-scene data format, `--data`), `ex_*.json` traps, `wrong/*.py` defective
  implementations, rewritten `EXAMPLES.md`/`quiz.json`/`CHECKLIST.md`/`README.md`.
- **Stage 3:** `transcript.md` rewritten — 30 slides, 5 parts, 155 sentences, 1,168 spoken words,
  lint 0 problems; `tools/lab04-notes/LESSON_PLANS.md`; `stage3_facts.py` (74 PASS).
- **Stage 4:** `platform/tools/single-layer-region/` rebuilt as pure model + strings (EN/FR/ZH
  same-shape) + UI on `createChallengeLab`; learner artifact = recorded marker list behind a
  `userActed` gate; 10 challenges + 5 pure-view widgets; tests
  `tests/test_model_vs_checker.py` + `tests/test_lab_playwright.py`.
- **Stage 5 (ZH-native):** site repo from the lab7 template (`git init -b main`); trilingual
  `build_site.py` building `docs/{,fr,zh/}` (page + lab each), EN|FR|中文 switcher on every shell,
  Light/Dark toggle on `localStorage["site-theme"]` with storage-event sync, wide player wrap;
  per-language lab strings copies with a recursive shape check (`tools/strings_shape.mjs`);
  FR/ZH transcripts sentence-for-sentence (EN 155 = FR 155 = ZH 155).
- **Stage 5b (5 parts, trilingual):** per part — `lessons/part-N/storyboard.json` with
  en/fr/zh on every text and anchor (CJK anchors resolve like Latin ones) → silent drafts
  (`draft_timing.py`) → `check_lesson.py` 0/0 → `voice_build.py` ×3 voices (cached retry loop)
  → `subs_build.py` → final `docs/{,fr,zh/}lessons/part-N` (each carrying the other two
  languages as `--subs`) → `check_lesson.py` 0/0 ×3 → `build_player.py` ×3 → `build_site.py` →
  `test_site.py` + `test_lab_site.py`.
- **edge-tts outage riding (2026-12-21 evening):** a sustained `NoAudioReceived` burst stalled
  Part 2's voice synthesis (EN 5/27 cached). Resolution: three parallel persistent prefetch
  loops (one per language, slides 6-30) using `prefetch_voice.py` (now shipped as
  `lesson-animator/scripts/prefetch_voice.py` + `prefetch_loop.sh`), riding the outage until
  ALL_CACHED; completeness verified independently by recomputing expected cache keys
  (`sha1(voice|rate|text)[:16]`) from the transcripts (FR 127/127, ZH 127/127, EN 127/127).
  Part 2 was then completed by running the session's scripted `build/part-2/post_prefetch.sh`
  (voice_build ×3 from cache + words=exact assert + subs + 3 final builds + check_lesson 0/0 ×3)
  plus players ×3 + site rebuild + both suites (298 / 428 checks, 0 failed), and the runner
  resumed at `--stage 5b --part 3` (warm caches made parts 3-5 fast).
- **Stage 6:** clone boundary check, rebuild, both suites re-run, `WHAT_CHANGED.md` +
  `ai-workflow/README.md` written, `UPGRADE_NOTES.md` moved to `tools/lab04-notes/`.

## 4. Verification Evidence (exact commands and recorded counts)

| Check | Command | Result |
|---|---|---|
| Sentence parity | `~/eda-venv/bin/python -B tools/check_sentences.py` | 30 slides; EN 155 = FR 155 = ZH 155 per slide; clean, exit 0 |
| Checker self-test | `python examples/width_check.py` (module) | 81 PASS, 0 FAIL, 0 DELTA (8 SKIP documented) |
| JS-vs-Python parity | `python examples/width_check.py --vs-node` | 97 PASS, **0 DELTA** (13 probes + hardcoded-copy guards) |
| Spoken-facts check | `python tools/lab04-notes/stage3_facts.py` | 74 PASS, 0 FAIL |
| Lab model vs checker | `python platform/tools/single-layer-region/tests/test_model_vs_checker.py` | 240 PASS, 0 FAIL (8/8 tampers caught) |
| Lab Playwright | `python platform/tools/single-layer-region/tests/test_lab_playwright.py` | 95 PASS, 0 FAIL (positives incl. real canvas clicks, 11 negatives, 5 widgets, purity, FR smoke) |
| Anti-gaming invariant | inside both lab suites | **0/10** cleared on load/Start/Reset/Reveal/Reveal+edit (upstream was 8/8) |
| Lesson pages (5 parts × 3 languages) | `python ~/.vibe/skills/lesson-animator/scripts/check_lesson.py docs/{,fr,zh}/lessons/part-N/index.html` | all 15 pages: **0 errors, 0 warnings**; claims all-equal; pattern data all-equal (dataDiffer 0); words=exact ×3 voices; CJK anchors resolve |
| Site suite (final) | `python tools/test_site.py` (serve.py docs :8090) | **352 checks, 0 failed** (EN 108, FR 108, ZH 120, static 16; 5/5 parts ×3; part-1 auto-load; theme sync; trilingual switcher; subpath-safe links; 0 console errors) |
| Lab site suite (final) | `python tools/test_lab_site.py` | **428 checks, 0 failed** (EN/FR/ZH; widgets; 0/N anti-gaming in all three languages) |
| Lab strings shape | `node tools/strings_shape.mjs` × 3 copies | same shape (en, fr, zh) |
| Clone boundaries | `git -C eda-learning-lab04 status --porcelain` | changes only in the module dir and tool dir; nothing committed |

Per-part site-suite progression: 268 (part 1) → 298 (part 2, orchestrator-completed) → 316
(part 3) → 352 (part 5/final). Total lesson audio: EN 9.4 min / FR 10.3 min / ZH 10.6 min.

**Known cosmetic issue (documented, unfixed):** the pattern scene's verdict `badge()` sizes its
rect with `text.length * 7.2 + 18`, so ZH (CJK) badge text overflows by a few px — present in
parts 2-5 ZH pages, engine-level, recorded with the recommended fix in the lesson-animator
CHANGELOG (not applied to avoid late-cycle layout churn).

## 5. Skill Feedback Loop (Step 7)

Folded back into `~/.vibe/skills` in commit **`583df12a12915394097adba9f13c585e1a2843d8`**
("Step 7 (learn_pattern_matching Lab 04): edge-tts outage riding + audit_lab quiz-key fix +
CJK badge known issue"):

1. **`lesson-animator/scripts/prefetch_voice.py` + `prefetch_loop.sh`** (new) — persistent
   per-language voice-cache warmers that ride `NoAudioReceived` outage bursts (parallel loops
   per language, cache-resume, `ALL_CACHED` exit); proven during this lab's outage (~10x
   throughput; 381 clips across slides 6-30 × 3 languages in ~50 min).
2. **`lesson-animator/CHANGELOG.md`** — outage-riding field notes (parallel loops, independent
   cache-key verification method) + the CJK badge-width known issue with the recommended engine
   fix recorded for the next version.
3. **`lab-upgrade/scripts/audit_lab.py`** — now accepts both quiz.json schemas (`items` and
   `questions`, with `prompt`/`question`/`q` text fields); a module's key must never be renamed
   to match a script bug (Lab 04 Stage 1 finding; fix verified: 8 items read correctly).
4. **`auto-lab/SKILL.md`** — ZH-native runner note + the outage-riding resume procedure
   (parallel prefetch loops → verify cache keys → `--stage 5b --part N`).

Earlier commits from the joint run (recorded for provenance): `e3e0e13` (Lab 03 Step 7:
pre-flight checkers + Gate 0 harness + runner conventions), `1c7c546` (lesson-animator 5.9
pattern scene), `792a0d0` (SKILL.md description trim).

## 6. Post-publication engine fix — lesson-animator v5.9.1 (2026-12-21, late)

**Bug**: "the last Pause & Predict question skips to the end / jumps to the next video".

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

**Repro evidence (pre-fix)**: on a non-final part, validating the last question armed the player's
7 s next-part countdown at the validation instant; the jump fired mid-reaction / mid-tail while the
main audio was still paused (measured on the sister repo eda-detailed-routing-lesson03: jump at
dt=7.2 s with the main audio still paused at 93.78 s of 117.97 s — 24 s of tail cut off).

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

**Files changed in this repo**: docs/{,fr,zh}/lessons/lesson-engine.js + index.html (6 files) (engine flow: auto (v5.9 → v5.9.1)). Zero TTS: all audio,
timings and storyboards are byte-identical (`git diff --stat` shows only the engine/player files).

**Verification evidence**:
- `eda-pattern_matching-module-lab4 EN`: **PASS**
- `eda-pattern_matching-module-lab4 FR`: **PASS**
- `eda-pattern_matching-module-lab4 ZH`: **PASS**
- `eda-pattern_matching-module-lab4 mobile`: **PASS**
- `eda-pattern_matching-module-lab4 subpath`: **PASS**

Gate script: `~/.vibe/skills/auto-lab/scripts/test_last_question.py` (serves the site with HTTP Range
support — plain `http.server` lacks Range, Chromium then reports `seekable=[0,0]` and no seek lands).

**Skill feedback loop (Step 7)**: the fix and the regression gate were folded back into
`~/.vibe/skills/` — lesson-animator v5.9.1 (`engine/player.html`, `engine/lesson-engine.js`,
`scripts/build_lesson.py` VERSION, `SKILL.md`, `CHANGELOG.md`) commit `acf32e79db2e8d88f99ab22e4e63369bb2557393`; auto-lab mandatory
Gate 5 rule + `scripts/test_last_question.py` commit `a5e57d265c1ebfcfd3499cc97e445115284da40d`.


### Mobile-First UI/UX Upgrade (2026-12-22) — Step 7 addendum

UI/HTML/CSS/JS only; zero TTS regeneration. Mobile audit (390x844+844x390, Light+Dark, EN/FR/ZH)
found and fixed: shell horizontal overflow from unwrapped inline `<code>` (Lab3: 88px), cramped
≤640px header, <44px lab touch targets, non-full-bleed canvas, late 860px stack breakpoint.
Fixes shipped as `site_src/page.css` append + `site_src/lab-mobile.css` (injected by `build_site.py`)
+ shell iframe ResizeObserver auto-height in `site_src/index.html.tmpl`.
All verification green (test_site, test_lab_site, check_lesson 0/0, test_last_question PASS×3,
mobile audit 0 overflow). Patterns folded into `~/.vibe/skills/` at commit `551d7ef0961e49d98985356048d66bddca4ffa17`
(`lesson-animator/reference/mobile-ui-reference.css`, `auto-lab/scripts/mobile_audit.py`,
auto-lab SKILL.md §7 + Gate 5 landscape pass, lesson-animator CHANGELOG 5.9.3).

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

---

## Desktop Transport Bar Regression Fix (2026-12-22) — lesson-animator v5.10.1

UI/CSS only. **Zero TTS regeneration** — zero `.m4a` or timing files modified (verified via sha256
before/after snapshots + `git status`: only `docs/{,fr,zh}/lessons/` part pages + players changed).
Rebuilt from cached audio + timings via `build_lesson.py` + `build_player.py`
(15 part pages + 3 players).

### Problem (v5.10.0 regression, observed at ~1280px desktop)

1. **Scrubber crushed to ~30–48px** — the v5.10.0 desktop grid (`auto 1fr auto auto auto`, areas
   `"play scrub seg opts fs"` / `". time . . ."`) let the auto columns (seg 240px + opts ~518px
   max-content) take everything, leaving the `1fr` scrub column ~3% of the player width.
2. **Time readout wrapped vertically into 3 lines** ("0:00" / "/" / "1:47", measured 32×60px) — it
   sat in the crushed column with no `white-space: nowrap`.
3. **"Sounds" wrapped onto a stray second row** under the volume slider (`.opts` `flex-wrap: wrap`
   under grid pressure).

### Fix (lesson-animator v5.10.1, `engine/lesson.css` — additive only)

All new rules live in `@media (min-width: 641px)` blocks appended at the END of the file, so the
≤640px mobile cascade is bit-for-bit unchanged (verified: **0 differing pixels** vs v5.10.0 at
390×844; identical stage/transport metrics).

- Desktop (>640px) is now a **2-row flex layout**: row 1 = full-width `.scrub` (`flex: 0 0 100%`);
  row 2 = single line — [play] + [.time `nowrap`, `flex-shrink: 0`] on the left, `.seg`'s
  `margin-left: auto` pushing [seg] + [.opts `flex-wrap: nowrap`] + [.fsbtn `order: 1` — the DOM has
  fsbtn before opts; the v5.10.0 grid placed it last via grid-area] to the right. Every row-2 item
  is `flex-shrink: 0` (nothing squishes); `.transport` keeps `flex-wrap: wrap` as an anti-clipping
  safety valve (narrow widths wrap controls to extra rows instead of clipping off the right edge).
- Compact sizing fits the ~880px transport content of a 1280px desktop embedded via
  shell→player→part: 12.5px fonts, 5px 6–7px button padding, 50px volume slider, 3px opts gap, 6px
  column gap, 42px play / 36px fullscreen, `.scrub input { margin: 0 }` (Chromium UA gives range
  inputs a 2px margin that overhangs the track).
- Intermediate tier (641–939px part-page width) hides the 1.25×/1.75× pills + subtitles label text
  (the mobile pattern) + smaller volume, so row 2 stays one line at 1024×768 and 844×390 landscape.

### Measured results (1280×800 desktop, embedded via site shell → player → part)

| Metric | Before (v5.10.0) | After (v5.10.1) |
|---|---|---|
| Scrub width | 32px (**3.4%** of player) | **882px (96.3%)** via shell / 914px (96.4%) via player |
| Time readout | 32×60px (3 vertical lines) | **88×19px (single line)** |
| Row-2 controls | multiple rows, "Sounds" wrapped | **5/5 on one row, opts one row, 0 clipped** |
| Mobile 390×844 | stage 100% of iframe, 0 clipped | **unchanged — pixel-identical (0 diff px)** |

### Verification (all green)

- `check_lesson.py`: 15/15 part pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `tools/test_site.py`: **352 checks, 0 failed**
- `tools/test_lab_site.py`: **428 ok, 0 FAIL**
- `test_last_question.py`: **PASS** × 4 (EN, FR `--prefix fr/`, ZH `--prefix zh/`, mobile)
- Upgraded `mobile_audit.py` (with the new mandatory desktop transport gate): **108 checks, 0 failed** —
  desktop 1280×800 (via player AND shell, EN/FR/ZH): scrub ≥70% of player, time ≤28px single line,
  row 2 single row, opts single row, scrub own row, zero clipping + fresh desktop screenshots;
  mobile 390×844 + 844×390 (Light+Dark, EN/FR/ZH): stage ≥85%, zero clipped controls, fsbtn present

### Step 7 (skill feedback loop)

Folded into `~/.vibe/skills/` at commit **`e1a2813d4523bf8da687b23b571fcdcaa4e0b32f`**:
- `lesson-animator/engine/lesson.css` — v5.10.1 desktop 2-row flex transport (+ `VERSION = "5.10.1"` in `build_lesson.py`)
- `lesson-animator/CHANGELOG.md` + `SKILL.md` — 5.10.1 entries
- `auto-lab/scripts/mobile_audit.py` — mandatory desktop transport regression assertions at 1280×800
  (validated: the gate FAILS on v5.10.0 builds — scrub 3.4%, time 60px, opts wrapped — and passes on v5.10.1)
- `auto-lab/SKILL.md` — Gate 5 documents the mandatory desktop transport regression gate

---

## Hybrid Adaptive Mobile Video (2026-12-22) — lesson-animator v5.11.0

UI/HTML/CSS/JS only. **Zero TTS regeneration** — zero `.m4a` or timing files modified (verified via sha256
before/after snapshots: 76 media files checksummed, 0 changed). Rebuilt from cached audio + timings via
`build_lesson.py` + `build_player.py` (15 part pages + 3 players) + `build_site.py` (shell regenerated from
the patched sources: `build_site.py` iframe allow chain, `site_src/index.html.tmpl` sizeFrame guards +
pseudo-fs listener, `site_src/page.css` v5.11.0 block — applied idempotently by
`tools/patch_shell_v5110.py`). `tools/test_site.py`'s iframe-allow assertion updated to the new
`allow="autoplay; fullscreen; screen-wake-lock"` contract.

### What shipped

1. **Smart fullscreen** (`engine/lesson-engine.js`): `.fsbtn` tries native `requestFullscreen()`
   synchronously inside the tap handler, then `screen.orientation.lock("landscape")` on resolve
   (`unlock()` on exit). Both chain iframes carry `allowfullscreen` +
   `allow="autoplay; fullscreen; screen-wake-lock"` (player `.pl-frame`, shell `.lesson-player`).
2. **iOS pseudo-fullscreen fallback**: when native is unavailable/rejects (iPhone Safari), a CSS
   pseudo-fullscreen activates and posts `{type:"lesson-pseudo-fs"}` up part → player → shell; the
   top-level iframe expands to `position:fixed; inset:0; 100vw/100dvh; z-index:9999` with body scroll
   locked, plus a compact dismissible localized "Rotate phone for widescreen" hint (EN/FR/ZH) in
   portrait. Second tap restores every level cleanly.
3. **Screen Wake Lock** while playing (released on pause/ended/visibilitychange, silently skipped
   when unsupported/denied).
4. **Automatic landscape theater mode** at `(orientation:landscape) and (max-height:500px)`: shell
   chrome collapses (title card folded, player iframe viewport-locked via CSS `!important`), player
   chrome compacts (single-line title, one-row part list, nav folded, `.pl-frame` viewport-locked),
   part page folds its header and sizes the stage from the available HEIGHT with the exact 16:9 box
   preserved (`width: min(100%, (100dvh - chrome) * 16/9)`, centered) — zero overflow, zero clipping.

### Measured results (upgraded `viewport_audit.py` — gates validated to FAIL on the pre-v5.11.0 build first)

| Metric | Before (v5.10.1) | After (v5.11.0) |
|---|---|---|
| Landscape 844×390 part iframe viewport (via player) | 1250px content-sized (stage overflowed screen) | **314px viewport-locked** |
| Landscape 844×390 stage (via player / via shell) | 770×433 / 712×401 (overflowing) | **348×196 / 338×190 (16:9, fits)** |
| Landscape transport | below the fold | **visible, 0 clipped, captions non-overlapping** |
| Pseudo-fullscreen (stubbed reject) | none | **part→player→shell activate + restore, EN/FR/ZH** |
| Portrait 390×844 stage | 100% of iframe | **unchanged — 100%, 0 clipped** |
| Desktop 1280×800 scrub | 96.3–96.4% | **unchanged — 96.3–96.4%, time single line** |

### Verification (all green)

- `check_lesson.py`: 15/15 part pages (5 parts × EN/FR/ZH), **0 errors, 0 warnings**
- `tools/test_site.py`: **352 checks, 0 failed**
- `tools/test_lab_site.py`: **428 checks, 0 failed**
- `test_last_question_parallel.py`: **4/4 PASS** (EN/FR/ZH/mobile concurrent)
- Upgraded `viewport_audit.py` (with the mandatory v5.11.0 gates): **189 checks, 0 failed** — iframe allow chain,
  844×390 landscape theater (via player AND shell), pseudo-fs full-chain fallback + restore,
  portrait + desktop regression passes, fresh screenshots visually inspected

### Step 7 (skill feedback loop)

Folded into `~/.vibe/skills/` at commit **`474e463f09dc2d521df5e6123a7a6b2f16d1fa5f`**:
- `lesson-animator/engine/lesson-engine.js` — hybrid fsbtn handler (native + orientation lock + pseudo-fs
  fallback + rotate hint) + Screen Wake Lock; `engine/player.html` — allow chain + pseudo-fs relay +
  theater CSS; `engine/lesson.css` — pseudo-fs + theater blocks (additive, appended at end of file);
  `VERSION = "5.11.0"`; CHANGELOG + SKILL.md entries with measured metrics
- `auto-lab/scripts/viewport_audit.py` — mandatory v5.11.0 gates (allow chain, landscape theater,
  pseudo-fs fallback), validated to FAIL on pre-v5.11.0 builds (24/24 new assertions failed on v5.10.1)
- `auto-lab/SKILL.md` — Gate 5 documents the new mandatory gates
