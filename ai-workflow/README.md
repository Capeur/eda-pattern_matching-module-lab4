# How this lab was built with AI

Lab 04 (single-layer region, `min_width` — pattern matching course) was upgraded stage by stage with
Mistral Vibe, using the `lab-upgrade` skill, and the lessons are made with the `lesson-animator` skill
(v5.9 `pattern` scene). Every change was reviewed and run by the student; nothing was committed or pushed in
the teacher's repository, and this site repo is committed and pushed only when the student asks.

- The stage-by-stage record (`UPGRADE_NOTES.md`: decisions, golden cross-checks, commands, Gate 0 findings)
  lives outside both repos at `../../tools/lab04-notes/UPGRADE_NOTES.md`, next to `GATE0_AUDIT.md`,
  `LESSON_PLANS.md`, `stage3_facts.py` and the Stage 1–6 session logs.
- What the site is: **lessons only** (no slide video, no deck): five animated lessons, EN / FR / ZH voices,
  cross-language subtitles (one player per language), the 10-challenge browser lab, Track A (the checker and
  the example files), an 8-item quiz, the full transcript. See `../README.md` and `../WHAT_CHANGED.md`.

Stage 6 (hand-off, 2026-12-21) completed this page. What was built: a **lessons-only** trilingual site — five
animated lessons with EN/FR/ZH voices and cross-language subtitles, the browser lab, Track A, the quiz, the
full transcript — plus this record.

Timeline:

- Stages 1–4 done 2026-12-21: audit + Gate 0 (read-only), the golden checker with exact written rules and six
  trap instances, the 30-slide / 5-part transcript (lint clean, one idea per sentence), the browser lab
  rebuilt behind a `userActed` gate (0/10 pass on load / Start / Reset / reveal). Recorded in
  `../../tools/lab04-notes/UPGRADE_NOTES.md`.
- Stage 5, 2026-12-21: this site repo created from the `eda-placement-module-lab7` lessons-only template
  (fresh `git init -b main`); EN/FR/ZH shells, FR + ZH transcripts/EXAMPLES/quiz/lab strings, sentence-count
  check EN = FR = ZH per slide, theme toggle, both suites green.
- Stage 5b, 2026-12-21: storyboards one session per part (`lessons/part-1..5/`), voices built by the student
  (EN `en-US-AndrewMultilingualNeural`, FR `fr-FR-RemyMultilingualNeural`, ZH `zh-CN-YunxiNeural` — the ZH
  voice was added at the student's request in Part 1, overriding the original subtitles-only plan — all at
  `--rate=-4%`, word-exact timings), each part built into `docs/<lang>/lessons/part-N` with the other two
  languages as subtitles, players rebuilt after each part.
- Stage 6 (2026-12-21): clone `git status` verified (only the module dir and the tool dir changed, nothing
  committed), site rebuilt, both suites re-run green (`tools/test_site.py` 352 checks 0 failed;
  `tools/test_lab_site.py` 428 checks 0 failed), `../WHAT_CHANGED.md` written, this hand-off page created,
  `UPGRADE_NOTES.md` moved to `../../tools/lab04-notes/UPGRADE_NOTES.md`.

The problems met (wrong shared GOLDENS constants, the shared framework's N+1 widget injection, the upstream
8/8 auto-pass anti-gaming loopholes, edge-tts `NoAudioReceived` bursts during voice builds) and their fixes
are in `../WHAT_CHANGED.md` and the UPGRADE_NOTES. Result: all tests green — `tools/check_sentences.py`
clean (EN/FR/ZH 155 sentences), `tools/test_site.py` 352 checks 0 failed, `tools/test_lab_site.py` 428
checks 0 failed, the module checker 81 PASS / 0 FAIL / 0 DELTA, `"words": "exact"` on every part in all
three voices.
