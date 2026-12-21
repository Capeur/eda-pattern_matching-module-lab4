#!/usr/bin/env python3
"""Lab 04 (learn_pattern_matching / module01-05-single-layer-region) golden self-check.

Reference implementation of single-layer region WIDTH matching, with the exact written rules
(the Gate 0 verified parity semantics, locked here as unit tests):

1. One shape at a time.  Width is an INTRINSIC per-shape property; no pairs exist here
   (Lab 03's space rule compared two shapes — referenced in one sentence, never re-taught).
2. thin = min(w, h) with w = x1 - x0 and h = y1 - y0.  NOT area: a 1x100 shape has area 100
   but thin 1, and violates (the area pitfall is owned by this lab).
3. Per-layer limit lookup: limit = min_width[shape["layer"]].  A shape is NEVER judged by
   another layer's limit.
4. No rule, no marker: a shape whose layer has no min_width entry is skipped.
5. Strict comparison: a marker is produced only when thin < limit; thin == limit PASSES
   (canonical B: thin 3 vs M1's 3; V: thin 2 vs VIA's 2).
6. Marker schema: {"type": "width", "layer": layer, "shapes": [id], "value": thin,
   "limit": limit} — the same marker schema as Lab 03's space markers (reused, not re-taught).
7. Marker list order: input shape order.  An optional layer filter restricts the run to one
   layer.  There is no tie-break: the order is exactly the input order.
8. Coordinates must be integers.  Float policy: non-integer input is rejected up front; the
   canonical instance is integer-only, which keeps the Python and JS twins value-equal
   (Gate 0 found value DELTAs 2.75 vs 2 only on non-integer coordinates).

Usage (standard library only, run with python3 from anywhere):
  python3 examples/width_check.py                   # every golden table, PASS/FAIL
  python3 examples/width_check.py --show            # + full actual-vs-expected detail
  python3 examples/width_check.py --impl my_impl.py # also check a learner file
  python3 examples/width_check.py --vs-node         # + 0-DELTA parity vs the JS core
  python3 examples/width_check.py --json            # pattern-scene lesson data (stdout)
  python3 examples/width_check.py --json --data examples/ex_limit_flip.json

Learner API (--impl): a file defining any of
  width(s) -> int                                   (s["x1"] - s["x0"])
  height(s) -> int                                  (s["y1"] - s["y0"])
  thin(s) -> int                                    (min(width(s), height(s)))
  match_width(shapes, min_width, layer=None) -> list[dict]
where shapes are {"id", "layer", "x0", "y0", "x1", "y1"} dicts and min_width maps layer -> limit.
Missing functions are reported SKIP.  Anti-gaming (the Gate 0 loophole classes, closed here):
an implementation that returns memorized answers fails the synthetic probes, the reversed-input
checks and the limit sweep (none of those inputs appear in the module texts); an implementation
that mutates its input shapes fails the input-integrity check; an implementation that raises
fails its table (FAIL, not a crash); the quiz answers are recomputed from the implementation
itself, so a constant-returning match_width fails the quiz tables too.

--json emits EXACTLY the lesson-animator pattern-scene data shape (reference/storyboard.md,
"pattern" scene): chip, layers, colors, shapes, rules, markers, measurements.  rules is scoped
to min_width ONLY (Lab 04 owns width; min_space stays out so the scene derives no Lab 03 space
markers and carries no Lab 07 enclosure content, and the engine's both-ways marker check
passes).  markers lists the width markers in input shape order.  measurements lists every shape
with its w, h, thin, limit and verdict ("pass" / "violation" / "skipped" when the layer has no
rule); the engine re-verifies each measurement's value against min(w, h) recomputed from the
shapes.

Exit code: 0 = no FAIL and no DELTA, 1 = any FAIL or DELTA.  SKIP never fails the run.
"""
from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # keep the read-only common/ tree free of __pycache__

HERE = Path(__file__).resolve().parent                      # examples/
MODULE = HERE.parent                                        # module01-05-single-layer-region
COURSE = MODULE.parent                                      # learn_pattern_matching
ROOT = COURSE.parent.parent                                 # clone root
DEFAULT_DATA = HERE / "tiny_patterns.json"
DEFAULT_CORE_JS = ROOT / "platform" / "assets" / "pattern-matching-core.js"
COMMON_DIR = COURSE / "common"
QUIZ_PATH = MODULE / "quiz.json"

LAYER_COLORS = {"M1": "#2a6f97", "M2": "#bc4749", "VIA": "#6a994e"}  # course core palette
FALLBACK_COLOR = "#555"  # the JS core's draw fallback for unlisted layers

# --------------------------------------------------------------------------------------
# Reference implementation (the exact rules of the docstring)
# --------------------------------------------------------------------------------------

def width(s: dict) -> int:
    """w = x1 - x0."""
    return s["x1"] - s["x0"]


def height(s: dict) -> int:
    """h = y1 - y0."""
    return s["y1"] - s["y0"]


def thin(s: dict) -> int:
    """Region thinness: min(w, h) — NOT area (a 1x100 shape has area 100 but thin 1)."""
    return min(width(s), height(s))


def match_width(shapes: list, min_width: dict, layer=None) -> list:
    """All width markers, under the exact rules of the module docstring.

    Per shape in input order: skip when a layer filter is given and the shape is on another
    layer; skip when the shape's layer has no min_width rule; marker when thin < limit
    (strict — equality passes).  Markers follow input shape order; no tie-break exists.
    """
    markers = []
    for s in shapes:
        if layer is not None and s["layer"] != layer:
            continue
        limit = min_width.get(s["layer"])
        if limit is None:
            continue
        t = thin(s)
        if t < limit:
            markers.append({
                "type": "width",
                "layer": s["layer"],
                "shapes": [s["id"]],
                "value": t,
                "limit": limit,
            })
    return markers


def validate_integer_coords(shapes: list) -> None:
    """Float policy: reject non-integer coordinates (rule 8)."""
    for s in shapes:
        for k in ("x0", "y0", "x1", "y1"):
            v = s[k]
            if isinstance(v, bool) or not isinstance(v, int):
                raise ValueError(f"shape {s.get('id')!r}: {k}={v!r} is not an integer")


def load_instance(path: Path) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_integer_coords(data["shapes"])
    return data


def by_id(data: dict, sid: str) -> dict:
    for s in data["shapes"]:
        if s["id"] == sid:
            return s
    raise KeyError(sid)


def S(sid, layer, x0, y0, x1, y1):
    return {"id": sid, "layer": layer, "x0": x0, "y0": y0, "x1": x1, "y1": y1}


def norm_markers(markers) -> list:
    """Canonical comparable form of a marker list (ordered)."""
    if not isinstance(markers, list):
        return [("NOT-A-LIST", type(markers).__name__)]
    out = []
    for m in markers:
        if not isinstance(m, dict):
            out.append(("NOT-A-DICT", repr(m)))
            continue
        out.append((
            m.get("type"), m.get("layer"), tuple(m.get("shapes") or []),
            m.get("value"), m.get("limit"),
        ))
    return out


# --------------------------------------------------------------------------------------
# Golden tables (expected values locked from the Gate 0 verified parity runs; every table
# is recomputed at runtime and compared against these constants)
# --------------------------------------------------------------------------------------

PROBE_RULES = {"M1": 3, "M2": 3, "VIA": 2}  # same limits as the canonical instance / JS core RULES

PROBES = {
    # thin exactly == limit must PASS (strict <); F thin 2 must FAIL (Gate 0 probe c)
    "p1_equal_limit": [S("E", "M1", 0, 0, 4, 3), S("F", "M1", 10, 0, 12, 9)],
    # area pitfall: G is 1x100 — area 100 but thin 1 -> violates (area is the wrong metric)
    "p2_area_pitfall": [S("G", "M1", 0, 0, 1, 100)],
    # per-layer lookup: P on VIA (thin 2 == VIA's 2) passes; Q on M1 (thin 2 < M1's 3) is
    # flagged with M1's limit — neither shape may be judged by the other layer's limit
    "p3_per_layer": [S("P", "VIA", 0, 0, 2, 2), S("Q", "M1", 10, 0, 12, 2)],
    # layer with no min_width rule -> skipped, even though thin 1 would violate any limit
    "p4_no_rule": [S("R", "M3", 0, 0, 1, 1)],
    # two violating shapes: marker list order follows input shape order
    "p5_input_order": [S("Z", "M1", 0, 0, 1, 5), S("Y", "M1", 10, 0, 12, 2)],
    # wide and flat: w 10, h 2 -> thin 2 (catches implementations that use w only)
    "p6_wide_flat": [S("W", "M1", 0, 0, 10, 2)],
    # tall and thin: w 2, h 10 -> thin 2 (catches implementations that use h only)
    "p7_tall_thin": [S("T", "M1", 0, 0, 2, 10)],
}

# Extra example instances (files in examples/), each flipping exactly one idea.
EXAMPLE_FILES = [
    "ex_equal_limit.json",   # thin == limit PASSES (strict <)
    "ex_area_pitfall.json",  # 1x100: area 100, thin 1 -> violates
    "ex_per_layer.json",     # each shape judged by its OWN layer's limit only
    "ex_no_rule.json",       # a layer without a min_width rule is skipped
    "ex_input_order.json",   # marker list order = input shape order
    "ex_limit_flip.json",    # the min_width limit flips which shapes violate
]


def M(layer, shapes, value, limit):
    return {"type": "width", "layer": layer, "shapes": shapes, "value": value, "limit": limit}


def build_tables(canonical: dict, examples: dict) -> list:
    """Every match_width golden table: {id, title, why, shapes, rules, layer, expected}."""
    cshapes = canonical["shapes"]
    crules = canonical["rules"]["min_width"]
    rev = list(reversed(cshapes))
    ex = lambda name: examples[name]  # noqa: E731
    tables = [
        # --- canonical instance ---
        {"id": "canonical_all", "title": "Canonical chip, all layers",
         "why": "only D violates: thin 1 < min_width[M1] 3; A 4, B 3 (= limit), C 4 (M2), V 2 (= VIA limit) pass",
         "shapes": cshapes, "rules": crules, "layer": None,
         "expected": [M("M1", ["D"], 1, 3)]},
        {"id": "canonical_m1", "title": "Canonical chip, layer filter M1",
         "why": "same single D marker when only M1 shapes are considered",
         "shapes": cshapes, "rules": crules, "layer": "M1",
         "expected": [M("M1", ["D"], 1, 3)]},
        {"id": "canonical_m2", "title": "Canonical chip, layer filter M2",
         "why": "C (M2) has thin 4 >= min_width[M2] 3: no marker",
         "shapes": cshapes, "rules": crules, "layer": "M2", "expected": []},
        {"id": "canonical_via", "title": "Canonical chip, layer filter VIA",
         "why": "V (VIA) has thin 2 == min_width[VIA] 2: equality passes, no marker",
         "shapes": cshapes, "rules": crules, "layer": "VIA", "expected": []},
        {"id": "canonical_reversed", "title": "Canonical chip, shapes reversed",
         "why": "reversed input still gives exactly the D marker (per-shape rule, input order)",
         "shapes": rev, "rules": crules, "layer": None,
         "expected": [M("M1", ["D"], 1, 3)]},
        # --- synthetic probes (inputs that appear in NO module text) ---
        {"id": "p1_equal_limit", "title": "Probe: thin exactly at the limit",
         "why": "E thin 3 == limit 3 passes (strict <); F thin 2 < 3 is flagged, value 2",
         "shapes": PROBES["p1_equal_limit"], "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["F"], 2, 3)]},
        {"id": "p2_area_pitfall", "title": "Probe: 1x100 shape (area pitfall)",
         "why": "area 100 would pass, but thin = min(1, 100) = 1 < 3 violates: value 1",
         "shapes": PROBES["p2_area_pitfall"], "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["G"], 1, 3)]},
        {"id": "p3_per_layer", "title": "Probe: per-layer limit lookup",
         "why": "P (VIA, thin 2 == VIA's 2) passes; Q (M1, thin 2) is flagged with M1's limit 3 — never VIA's",
         "shapes": PROBES["p3_per_layer"], "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["Q"], 2, 3)]},
        {"id": "p4_no_rule", "title": "Probe: layer without a min_width rule",
         "why": "R is on M3, which has no rule: skipped, no marker (thin 1 would violate any limit)",
         "shapes": PROBES["p4_no_rule"], "rules": PROBE_RULES, "layer": None, "expected": []},
        {"id": "p5_input_order", "title": "Probe: two violations, input order [Z, Y]",
         "why": "marker list order follows input shape order: [Z] value 1 then [Y] value 2",
         "shapes": PROBES["p5_input_order"], "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["Z"], 1, 3), M("M1", ["Y"], 2, 3)]},
        {"id": "p5_reversed", "title": "Probe: same shapes, input order [Y, Z]",
         "why": "reversed input reverses the marker list: [Y] value 2 then [Z] value 1",
         "shapes": list(reversed(PROBES["p5_input_order"])), "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["Y"], 2, 3), M("M1", ["Z"], 1, 3)]},
        {"id": "p6_wide_flat", "title": "Probe: wide and flat (w 10, h 2)",
         "why": "thin = min(10, 2) = 2 < 3 violates; an implementation using w only would pass it",
         "shapes": PROBES["p6_wide_flat"], "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["W"], 2, 3)]},
        {"id": "p7_tall_thin", "title": "Probe: tall and thin (w 2, h 10)",
         "why": "thin = min(2, 10) = 2 < 3 violates; an implementation using h only would pass it",
         "shapes": PROBES["p7_tall_thin"], "rules": PROBE_RULES, "layer": None,
         "expected": [M("M1", ["T"], 2, 3)]},
        # --- extra example files ---
        {"id": "ex_equal_limit", "title": "ex_equal_limit.json",
         "why": "E thin 3 == limit 3 passes; F thin 2 < 3 is flagged: exactly one marker, value 2",
         "shapes": ex("ex_equal_limit.json")["shapes"],
         "rules": ex("ex_equal_limit.json")["rules"]["min_width"], "layer": None,
         "expected": [M("M1", ["F"], 2, 3)]},
        {"id": "ex_area_pitfall", "title": "ex_area_pitfall.json",
         "why": "G is 1x100: area 100 but thin 1 < 3 -> one marker, value 1 (area is the wrong metric)",
         "shapes": ex("ex_area_pitfall.json")["shapes"],
         "rules": ex("ex_area_pitfall.json")["rules"]["min_width"], "layer": None,
         "expected": [M("M1", ["G"], 1, 3)]},
        {"id": "ex_per_layer", "title": "ex_per_layer.json",
         "why": "P (M1, thin 4) passes M1's 3 although it would fail M2's 5; Q (M2, thin 4) is flagged with M2's own limit 5",
         "shapes": ex("ex_per_layer.json")["shapes"],
         "rules": ex("ex_per_layer.json")["rules"]["min_width"], "layer": None,
         "expected": [M("M2", ["Q"], 4, 5)]},
        {"id": "ex_no_rule", "title": "ex_no_rule.json",
         "why": "R (M3) has no rule and is skipped; S (M1, thin 1) is flagged: exactly one marker",
         "shapes": ex("ex_no_rule.json")["shapes"],
         "rules": ex("ex_no_rule.json")["rules"]["min_width"], "layer": None,
         "expected": [M("M1", ["S"], 1, 3)]},
        {"id": "ex_input_order", "title": "ex_input_order.json",
         "why": "two violations in input order [Z, Y]: markers [Z] value 1 then [Y] value 2",
         "shapes": ex("ex_input_order.json")["shapes"],
         "rules": ex("ex_input_order.json")["rules"]["min_width"], "layer": None,
         "expected": [M("M1", ["Z"], 1, 3), M("M1", ["Y"], 2, 3)]},
        {"id": "ex_limit_flip", "title": "ex_limit_flip.json (min_width M1 = 5)",
         "why": "limit 5 flips A (thin 4) and B (thin 3) to violations alongside D: 3 markers in input order",
         "shapes": ex("ex_limit_flip.json")["shapes"],
         "rules": ex("ex_limit_flip.json")["rules"]["min_width"], "layer": None,
         "expected": [M("M1", ["A"], 4, 5), M("M1", ["B"], 3, 5), M("M1", ["D"], 1, 5)]},
    ]
    return tables


# Function-level tables for width / height / thin (checked against --impl too).
def build_func_tables(canonical: dict) -> list:
    A, B, D, C, V = (by_id(canonical, s) for s in ("A", "B", "D", "C", "V"))
    G = PROBES["p2_area_pitfall"][0]
    W = PROBES["p6_wide_flat"][0]
    T = PROBES["p7_tall_thin"][0]
    tables = []
    for sid, s, w, h in (("A", A, 8, 4), ("B", B, 4, 3), ("D", D, 1, 6), ("C", C, 10, 4),
                         ("V", V, 2, 2), ("G", G, 1, 100), ("W", W, 10, 2), ("T", T, 2, 10)):
        tables.append({"id": f"width_{sid}", "fn": "width", "shape": s, "expected": w,
                       "why": f"{sid}.x1 - {sid}.x0 = {w}"})
        tables.append({"id": f"height_{sid}", "fn": "height", "shape": s, "expected": h,
                       "why": f"{sid}.y1 - {sid}.y0 = {h}"})
        tables.append({"id": f"thin_{sid}", "fn": "thin", "shape": s, "expected": min(w, h),
                       "why": f"min({w}, {h}) = {min(w, h)}" + (" (area 100 is the wrong metric)" if sid == "G" else "")})
    return tables


# Limit sweep on the canonical shapes (the min_width trade-off slider idea): the M1 limit
# runs 1..10 while M2 stays 3 and VIA stays 2.  M1 thins are A 4, B 3, D 1; C (M2, thin 4)
# and V (VIA, thin 2) never flag in this range.
SWEEP_LIMITS = list(range(1, 11))
SWEEP_EXPECTED_COUNTS = [0, 1, 1, 2, 3, 3, 3, 3, 3, 3]


# --------------------------------------------------------------------------------------
# Quiz verification: every quiz answer is recomputed from the backend (reference or --impl)
# --------------------------------------------------------------------------------------

class _Skip(Exception):
    """Raised by a quiz spec when the backend lacks the function it needs."""


def need(backend, name):
    fn = getattr(backend, name, None)
    if fn is None:
        raise _Skip(name)
    return fn


def quiz_specs() -> dict:
    """qid -> fn(ctx) -> the exact text of the correct choice, computed from the backend."""
    def q1(ctx):
        d = ctx["canonical"]
        ms = need(ctx["backend"], "match_width")(d["shapes"], d["rules"]["min_width"], None)
        return str(len(ms))

    def q2(ctx):
        d = ctx["canonical"]
        ms = need(ctx["backend"], "match_width")(d["shapes"], d["rules"]["min_width"], None)
        if len(ms) != 1:
            return f"{len(ms)} markers (expected exactly one)"
        return ms[0]["shapes"][0]

    def q3(ctx):
        return str(ctx["canonical"]["rules"]["min_width"]["M1"])

    def q4(ctx):
        d = ctx["canonical"]
        ms = need(ctx["backend"], "match_width")(d["shapes"], d["rules"]["min_width"], None)
        m = next((m for m in ms if m.get("shapes") == ["D"]), None)
        return str(m["value"]) if m else "no marker on D"

    def q5(ctx):
        d = ctx["canonical"]
        b = by_id(d, "B")
        t = need(ctx["backend"], "thin")(b)
        limit = d["rules"]["min_width"][b["layer"]]
        if t < limit:
            return f"Yes: thin {t} < limit {limit}"
        if t == limit:
            return f"No: thin {t} equals the limit {limit}, and equality passes"
        return f"No: thin {t} exceeds the limit {limit}"

    def q6(ctx):
        d = ctx["examples"]["ex_area_pitfall.json"]
        ms = need(ctx["backend"], "match_width")(d["shapes"], d["rules"]["min_width"], None)
        if len(ms) != 1:
            return f"{len(ms)} markers (expected exactly one)"
        return f"One marker with value {ms[0]['value']}"

    def q7(ctx):
        d = ctx["examples"]["ex_per_layer.json"]
        ms = need(ctx["backend"], "match_width")(d["shapes"], d["rules"]["min_width"], None)
        if len(ms) != 1:
            return f"{len(ms)} markers (expected exactly one)"
        m = ms[0]
        return f"{m['shapes'][0]}, with {m['layer']}'s own limit {m['limit']}"

    def q8(ctx):
        ms = need(ctx["backend"], "match_width")(PROBES["p4_no_rule"], PROBE_RULES, None)
        return "It is skipped: no marker" if not ms else f"{len(ms)} marker(s) (expected none)"

    return {"q1": q1, "q2": q2, "q3": q3, "q4": q4, "q5": q5, "q6": q6, "q7": q7, "q8": q8}


# --------------------------------------------------------------------------------------
# Backends: the reference, or a learner --impl module
# --------------------------------------------------------------------------------------

class ReferenceBackend:
    name = "reference"
    width = staticmethod(width)
    height = staticmethod(height)
    thin = staticmethod(thin)
    match_width = staticmethod(match_width)


class ImplBackend:
    """Wraps a learner module; missing functions stay missing (reported SKIP)."""

    def __init__(self, module, path):
        self.name = f"impl:{Path(path).name}"
        self.width = getattr(module, "width", None)
        self.height = getattr(module, "height", None)
        self.thin = getattr(module, "thin", None)
        self.match_width = getattr(module, "match_width", None)


def load_impl(path: Path):
    spec = importlib.util.spec_from_file_location("learner_impl_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# --------------------------------------------------------------------------------------
# Result collection and reporting
# --------------------------------------------------------------------------------------

class Results:
    def __init__(self, show: bool):
        self.show = show
        self.counts = {"PASS": 0, "FAIL": 0, "SKIP": 0, "DELTA": 0}
        self.failures = []

    def report(self, status: str, group: str, tid: str, title: str, detail: str = ""):
        self.counts[status] = self.counts.get(status, 0) + 1
        line = f"[{status}] {group}/{tid} — {title}"
        print(line)
        if self.show and detail:
            for ln in detail.rstrip().splitlines():
                print(f"         {ln}")
        if status in ("FAIL", "DELTA"):
            self.failures.append(f"{group}/{tid}: {title}")

    def summary(self) -> int:
        c = self.counts
        print(f"\nRESULT: {c['PASS']} PASS, {c['FAIL']} FAIL, {c['DELTA']} DELTA, {c['SKIP']} SKIP")
        if self.failures:
            print("Failures:")
            for f in self.failures:
                print(f"  - {f}")
        return 1 if (c["FAIL"] or c["DELTA"]) else 0


def pretty(obj) -> str:
    return json.dumps(obj, indent=2, default=str)


# --------------------------------------------------------------------------------------
# Table runners
# --------------------------------------------------------------------------------------

def run_match_tables(res: Results, tables: list, backend, impl_mode: bool):
    for t in tables:
        fn = backend.match_width
        if fn is None:
            res.report("SKIP", "match", t["id"], t["title"] + " (no match_width in impl)")
            continue
        shapes = copy.deepcopy(t["shapes"])
        snapshot = copy.deepcopy(shapes)
        try:
            got = fn(shapes, copy.deepcopy(t["rules"]), t["layer"])
        except Exception as e:  # learner code may raise; that is a FAIL, not a crash
            res.report("FAIL", "match", t["id"], t["title"], f"raised {type(e).__name__}: {e}")
            continue
        if impl_mode and shapes != snapshot:
            res.report("FAIL", "match", t["id"], t["title"] + " — impl MUTATED its input shapes")
            continue
        ok = norm_markers(got) == norm_markers(t["expected"])
        detail = ""
        if res.show or not ok:
            detail = f"expected: {pretty(t['expected'])}\nactual:   {pretty(got)}"
        res.report("PASS" if ok else "FAIL", "match", t["id"],
                   t["title"] + ("" if ok else f" — why: {t['why']}"), detail)


def run_func_tables(res: Results, tables: list, backend, impl_mode: bool):
    for t in tables:
        fn = getattr(backend, t["fn"], None)
        if fn is None:
            res.report("SKIP", "func", t["id"], f"{t['fn']} (no {t['fn']} in impl)")
            continue
        s = copy.deepcopy(t["shape"])
        snapshot = copy.deepcopy(s)
        try:
            got = fn(s)
        except Exception as e:
            res.report("FAIL", "func", t["id"], f"{t['fn']} raised {type(e).__name__}: {e}")
            continue
        if impl_mode and s != snapshot:
            res.report("FAIL", "func", t["id"], f"{t['fn']} MUTATED its input shape")
            continue
        ok = got == t["expected"]
        detail = f"expected: {t['expected']!r}\nactual:   {got!r}\nwhy: {t['why']}"
        res.report("PASS" if ok else "FAIL", "func", t["id"],
                   f"{t['fn']}({t['shape']['id']}) = {t['expected']!r}",
                   detail if (res.show or not ok) else "")


def run_sweep(res: Results, canonical: dict, backend, impl_mode: bool):
    fn = backend.match_width
    if fn is None:
        res.report("SKIP", "sweep", "limit_sweep", "no match_width in impl")
        return
    base_rules = canonical["rules"]["min_width"]
    bad = []
    rows = []
    for limit, expected_count in zip(SWEEP_LIMITS, SWEEP_EXPECTED_COUNTS):
        rules = dict(base_rules)
        rules["M1"] = limit
        got = fn(copy.deepcopy(canonical["shapes"]), rules, None)
        n = len(got) if isinstance(got, list) else -1
        rows.append(f"min_width.M1={limit}: {n} marker(s) (expected {expected_count})")
        if n != expected_count:
            bad.append(limit)
    ok = not bad
    detail = "\n".join(rows)
    res.report("PASS" if ok else "FAIL", "sweep", "limit_sweep",
               "min_width trade-off on the canonical shapes (M1 limit 1..10)"
               + ("" if ok else f" — wrong at limits {bad}"),
               detail if (res.show or not ok) else "")


def run_quiz(res: Results, ctx: dict, backend, impl_mode: bool):
    if not QUIZ_PATH.exists():
        res.report("SKIP", "quiz", "quiz_json", "quiz.json not found")
        return
    quiz = json.loads(QUIZ_PATH.read_text(encoding="utf-8"))
    specs = quiz_specs()
    for q in quiz.get("questions", []):
        qid = q.get("id")
        spec = specs.get(qid)
        if spec is None:
            res.report("SKIP", "quiz", qid, "no checker spec for this question")
            continue
        try:
            expected_text = spec(ctx)
        except _Skip as e:
            res.report("SKIP", "quiz", qid, f"needs backend function {e} (not in impl)")
            continue
        except Exception as e:
            res.report("FAIL", "quiz", qid, f"spec raised {type(e).__name__}: {e}")
            continue
        choices = q.get("choices") or []
        answer = q.get("answer")
        ok = isinstance(answer, int) and 0 <= answer < len(choices) and choices[answer] == expected_text
        detail = (f"choices[answer={answer}]: {choices[answer] if isinstance(answer, int) and 0 <= answer < len(choices) else answer!r}\n"
                  f"recomputed:  {expected_text}")
        res.report("PASS" if ok else "FAIL", "quiz", qid,
                   f"quiz answer recomputed from the {'impl' if impl_mode else 'reference'}",
                   detail if (res.show or not ok) else "")


# --------------------------------------------------------------------------------------
# common/ cross-check (read-only import): the reference must agree with the course twin
# --------------------------------------------------------------------------------------

def run_common_parity(res: Results, canonical: dict):
    try:
        sys.path.insert(0, str(COMMON_DIR))
        import patternutil  # noqa: F401
        import solvers
    except Exception as e:
        res.report("SKIP", "common", "import", f"common/ not importable ({type(e).__name__}: {e})")
        return
    finally:
        if str(COMMON_DIR) in sys.path:
            sys.path.remove(str(COMMON_DIR))

    def common_match(shapes, rules, layer):
        data = {"shapes": copy.deepcopy(shapes), "rules": {"min_width": copy.deepcopy(rules)}}
        return solvers.match_width(data, layer)

    cshapes = canonical["shapes"]
    crules = canonical["rules"]["min_width"]
    cases = [("canonical_all", cshapes, crules, None),
             ("canonical_m1", cshapes, crules, "M1"),
             ("canonical_m2", cshapes, crules, "M2"),
             ("canonical_via", cshapes, crules, "VIA"),
             ("canonical_reversed", list(reversed(cshapes)), crules, None)]
    for name, shapes in PROBES.items():
        cases.append((name, shapes, PROBE_RULES, None))
    cases.append(("p5_reversed", list(reversed(PROBES["p5_input_order"])), PROBE_RULES, None))

    for cid, shapes, rules, layer in cases:
        ref = match_width(copy.deepcopy(shapes), rules, layer)
        try:
            com = common_match(shapes, rules, layer)
        except Exception as e:
            res.report("FAIL", "common", cid, f"common solvers.match_width raised {type(e).__name__}: {e}")
            continue
        ok = norm_markers(ref) == norm_markers(com)
        res.report("PASS" if ok else "FAIL", "common", cid,
                   f"reference == common/solvers.py match_width (layer={layer})",
                   f"reference: {pretty(ref)}\ncommon:    {pretty(com)}" if (res.show or not ok) else "")

    for t in build_func_tables(canonical):
        ref = globals()[t["fn"]](t["shape"])
        com = getattr(patternutil, t["fn"])(t["shape"]) if hasattr(patternutil, t["fn"]) else None
        if com is None:
            res.report("SKIP", "common", t["id"], f"common/patternutil.py has no {t['fn']}")
            continue
        ok = ref == com
        res.report("PASS" if ok else "FAIL", "common", t["id"],
                   f"reference == common/patternutil.py {t['fn']} ({t['shape']['id']})",
                   f"reference: {ref!r}\ncommon:    {com!r}" if (res.show or not ok) else "")


# --------------------------------------------------------------------------------------
# --vs-node: 0-DELTA parity against the browser lab's JS core
# --------------------------------------------------------------------------------------

NODE_PROBE_MJS = """\
import fs from "node:fs";
import { pathToFileURL } from "node:url";
const [corePath, probesPath, outPath] = process.argv.slice(2);
const core = await import(pathToFileURL(corePath).href);
const probes = JSON.parse(fs.readFileSync(probesPath, "utf8"));
const results = {};
for (const [name, p] of Object.entries(probes)) results[name] = core.matchWidth(p.shapes, p.layer ?? null);
fs.writeFileSync(outPath, JSON.stringify({ starter: core.STARTER, rules: core.RULES, chip: core.CHIP, results }));
"""


def run_vs_node(res: Results, canonical: dict, core_js: Path):
    node = shutil.which("node")
    if node is None:
        res.report("SKIP", "vs-node", "node", "node not found on PATH")
        return
    if not core_js.exists():
        res.report("SKIP", "vs-node", "core", f"JS core not found: {core_js}")
        return

    cshapes = canonical["shapes"]
    probes = {
        "canonical_all": {"shapes": cshapes, "layer": None},
        "canonical_m1": {"shapes": cshapes, "layer": "M1"},
        "canonical_m2": {"shapes": cshapes, "layer": "M2"},
        "canonical_via": {"shapes": cshapes, "layer": "VIA"},
        "canonical_reversed": {"shapes": list(reversed(cshapes)), "layer": None},
    }
    for name, shapes in PROBES.items():
        probes[name] = {"shapes": shapes, "layer": None}
    probes["p5_reversed"] = {"shapes": list(reversed(PROBES["p5_input_order"])), "layer": None}

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / "probe.mjs").write_text(NODE_PROBE_MJS, encoding="utf-8")
        (td / "probes.json").write_text(json.dumps(probes), encoding="utf-8")
        proc = subprocess.run(
            [node, str(td / "probe.mjs"), str(core_js), str(td / "probes.json"), str(td / "out.json")],
            capture_output=True, text=True, timeout=120)
        if proc.returncode != 0 or not (td / "out.json").exists():
            res.report("FAIL", "vs-node", "probe", "node probe failed",
                       (proc.stdout + proc.stderr).strip()[:2000])
            return
        out = json.loads((td / "out.json").read_text(encoding="utf-8"))

    # 1) hardcoded-copy guard: the JS core's STARTER/RULES/CHIP must equal tiny_patterns.json
    js_shapes, js_rules, js_chip = out["starter"], out["rules"], out["chip"]
    shape_diffs = []
    if [s["id"] for s in js_shapes] != [s["id"] for s in cshapes]:
        shape_diffs.append(f"input order: JS {[s['id'] for s in js_shapes]} vs JSON {[s['id'] for s in cshapes]}")
    for js_s in js_shapes:
        j = next((s for s in cshapes if s["id"] == js_s["id"]), None)
        if j is None:
            shape_diffs.append(f"{js_s['id']}: missing in JSON")
            continue
        for k in ("layer", "x0", "y0", "x1", "y1"):
            if js_s[k] != j[k]:
                shape_diffs.append(f"{js_s['id']}.{k}: JS {js_s[k]!r} vs JSON {j[k]!r}")
    ok = not shape_diffs
    res.report("PASS" if ok else "FAIL", "vs-node", "hardcoded_shapes",
               "JS core STARTER == tiny_patterns.json shapes (incl. input order)",
               "\n".join(shape_diffs) if (res.show or not ok) else "")

    rule_diffs = []
    for section in sorted(set(js_rules) | set(canonical["rules"])):
        a, b = js_rules.get(section, {}), canonical["rules"].get(section, {})
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k):
                rule_diffs.append(f"{section}.{k}: JS {a.get(k)!r} vs JSON {b.get(k)!r}")
    ok = not rule_diffs
    res.report("PASS" if ok else "FAIL", "vs-node", "hardcoded_rules",
               "JS core RULES == tiny_patterns.json rules",
               "\n".join(rule_diffs) if (res.show or not ok) else "")

    chip_diffs = [f"{k}: JS {js_chip.get(k)!r} vs JSON {canonical['chip'].get(k)!r}"
                  for k in ("x0", "y0", "x1", "y1") if js_chip.get(k) != canonical["chip"].get(k)]
    ok = not chip_diffs
    res.report("PASS" if ok else "FAIL", "vs-node", "hardcoded_chip",
               "JS core CHIP == tiny_patterns.json chip",
               "\n".join(chip_diffs) if (res.show or not ok) else "")

    # 2) match-output parity: JS matchWidth vs the Python reference, ordered deep-diff.
    #    Canonical probes use the JSON rules; synthetic probes use the JS-dumped rules
    #    (the JS core cannot inject rules — the hardcoded_rules check above binds the two).
    js_mw_rules = (out["rules"].get("min_width") or {})
    deltas = 0
    for name, p in probes.items():
        rules = canonical["rules"]["min_width"] if name.startswith("canonical") else js_mw_rules
        py = match_width(copy.deepcopy(p["shapes"]), rules, p["layer"])
        js = out["results"].get(name)
        ok = norm_markers(py) == norm_markers(js)
        if not ok:
            deltas += 1
        res.report("PASS" if ok else "DELTA", "vs-node", name,
                   f"JS matchWidth == Python reference (layer={p['layer']})",
                   f"python: {pretty(py)}\njs:     {pretty(js)}" if (res.show or not ok) else "")
    print(f"vs-node: {len(probes)} match probe(s), {deltas} DELTA (integer-coordinate scope; "
          f"float coordinates are rejected by rule 8)")


# --------------------------------------------------------------------------------------
# --json: the lesson-animator pattern-scene data shape (EXACTLY chip/layers/colors/shapes/
# rules/markers/measurements; rules scoped to min_width only — see module docstring)
# --------------------------------------------------------------------------------------

def pattern_scene_json(instance: dict) -> dict:
    shapes = instance["shapes"]
    validate_integer_coords(shapes)
    min_width = instance["rules"].get("min_width", {})
    markers = match_width(shapes, min_width, None)  # input shape order
    measurements = []
    for s in shapes:
        w, h, t = width(s), height(s), thin(s)
        limit = min_width.get(s["layer"])
        if limit is None:
            verdict = "skipped"       # no min_width rule for this layer (rule 4)
        else:
            verdict = "violation" if t < limit else "pass"
        measurements.append({
            "type": "width",
            "shapes": [s["id"]],
            "value": t,
            "limit": limit,
            "w": w,
            "h": h,
            "thin": t,
            "verdict": verdict,
        })
    colors = dict(LAYER_COLORS)
    for s in shapes:
        colors.setdefault(s["layer"], FALLBACK_COLOR)
    return {
        "chip": instance["chip"],
        "layers": instance.get("layers") or sorted({s["layer"] for s in shapes}),
        "colors": colors,
        "shapes": shapes,
        "rules": {"min_width": min_width},
        "markers": markers,
        "measurements": measurements,
    }


# --------------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------------

def resolve_path(arg: str) -> Path:
    """Resolve a user-given path: as given (CWD/absolute), then relative to examples/, then to the module dir."""
    p = Path(arg)
    if p.is_absolute() or p.exists():
        return p
    for base in (HERE, MODULE):
        alt = base / arg
        if alt.exists():
            return alt
    return p


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--show", action="store_true", help="print full actual-vs-expected detail")
    ap.add_argument("--impl", metavar="FILE", help="also check a learner implementation file")
    ap.add_argument("--vs-node", action="store_true", help="also diff against the JS core (0 DELTA)")
    ap.add_argument("--json", action="store_true", help="emit the pattern-scene lesson data (stdout)")
    ap.add_argument("--data", metavar="FILE", help="instance file (default: examples/tiny_patterns.json)")
    ap.add_argument("--core-js", metavar="FILE", default=str(DEFAULT_CORE_JS),
                    help="path to pattern-matching-core.js for --vs-node")
    args = ap.parse_args()

    data_path = resolve_path(args.data) if args.data else DEFAULT_DATA
    try:
        canonical = load_instance(data_path)
    except (ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"FAIL: {data_path}: {e}")
        print("(rule 8: coordinates must be integers — the float policy rejects non-integer input)")
        return 1

    examples = {}
    for name in EXAMPLE_FILES:
        p = HERE / name
        if p.exists():
            try:
                examples[name] = load_instance(p)
            except (ValueError, KeyError, json.JSONDecodeError) as e:
                print(f"FAIL: {p}: {e}")
                return 1

    if args.json:
        print(json.dumps(pattern_scene_json(canonical), indent=2))
        return 0

    res = Results(show=args.show)
    backend = ReferenceBackend()
    impl_mode = False
    if args.impl:
        impl_path = resolve_path(args.impl)
        if not impl_path.exists():
            print(f"FAIL: --impl file not found: {impl_path}")
            return 1
        try:
            module = load_impl(impl_path)
        except Exception as e:
            print(f"FAIL: cannot import --impl {impl_path}: {type(e).__name__}: {e}")
            return 1
        backend = ImplBackend(module, impl_path)
        impl_mode = True
        print(f"Checking implementation: {impl_path}\n")

    tables = build_tables(canonical, examples)
    run_match_tables(res, tables, backend, impl_mode)
    run_func_tables(res, build_func_tables(canonical), backend, impl_mode)
    run_sweep(res, canonical, backend, impl_mode)

    ctx = {"canonical": canonical, "examples": examples, "backend": backend}
    run_quiz(res, ctx, backend, impl_mode)

    if not impl_mode:
        run_common_parity(res, canonical)
    if args.vs_node:
        run_vs_node(res, canonical, Path(args.core_js))

    return res.summary()


if __name__ == "__main__":
    sys.exit(main())
