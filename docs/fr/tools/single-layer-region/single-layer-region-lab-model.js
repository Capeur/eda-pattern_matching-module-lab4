/**
 * single-layer-region-lab-model.js — PURE MODEL for the Lab 04 "Single-layer region
 * (width)" browser lab. No DOM and no UI text: importable from Node
 * (tests/test_model_vs_checker.py drives it with node) and from the UI
 * (single-layer-region.js), which takes all labels from
 * single-layer-region-strings.js.
 *
 * The rules implemented here are the canonical PYTHON rules of the module checker
 * courses/learn_pattern_matching/module01-05-single-layer-region/examples/width_check.py
 * (docstring rules 1-8, printed by --show):
 *   1. One shape at a time. Width is an INTRINSIC per-shape property; Lab 03's
 *      two-shape rule is referenced in one sentence in the strings, never re-taught.
 *   2. thin = min(w, h) with w = x1 - x0 and h = y1 - y0. NOT area: a 1x100 shape has
 *      area 100 but thin 1, and violates (the area pitfall is owned by this lab).
 *   3. Per-layer limit lookup: limit = min_width[shape.layer]. A shape is NEVER judged
 *      by another layer's limit.
 *   4. No rule, no marker: a shape whose layer has no min_width entry is skipped.
 *   5. Strict comparison: a marker only when thin < limit; thin == limit PASSES
 *      (canonical B: thin 3 vs M1's 3; V: thin 2 vs VIA's 2).
 *   6. Marker schema {type:"width", layer, shapes:[id], value:thin, limit} — the same
 *      marker schema Lab 03 introduced (reused, not re-taught).
 *   7. Marker list order: input shape order. An optional layer filter restricts the
 *      run to one layer. There is no tie-break.
 *   8. Coordinates are integers (the checker's float policy rejects non-integer input).
 *
 * The shipped platform/assets/pattern-matching-core.js agrees with these rules on every
 * integer probe (Gate 0: 0 DELTA) but hardcodes its instance and cannot inject rules; the
 * upgrade rules forbid editing platform/assets/, so the canonical rules are re-implemented
 * in this tool folder with the instance data mirrored from the module's examples/*.json
 * (tests diff every constant against the JSON files and against the shared core's
 * STARTER/CHIP). This IS the canonical JS core of the Stage 4 rebuild (UPGRADE_NOTES.md
 * Stage 4): tests/test_model_vs_checker.py proves this model equals the checker on every
 * table, probe, limit scan and trace, and that the challenge checks never pass on a
 * fresh state, a preset, or the study reveal.
 *
 * N+1 ban (CURRICULUM_MAP, Lab 04 row): this file contains ONLY the width rule
 * (min_width) — nothing owned by another lab appears here.
 */

// ---------------- instance data (mirrored from the module's examples/*.json) ----------------

function S(id, layer, x0, y0, x1, y1) {
  return { id, layer, x0, y0, x1, y1 };
}

export const INSTANCES = {
  // examples/tiny_patterns.json (the canonical Lab 02 instance; rules scoped to min_width)
  canonical: {
    chip: { x0: 0, y0: 0, x1: 24, y1: 16 },
    sliderLayer: "M1",
    shapes: [
      S("A", "M1", 2, 2, 10, 6),
      S("B", "M1", 11, 2, 15, 5),
      S("D", "M1", 18, 2, 19, 8),
      S("C", "M2", 4, 8, 14, 12),
      S("V", "VIA", 5, 3, 7, 5),
    ],
    minWidth: { M1: 3, M2: 3, VIA: 2 },
  },
  // examples/ex_equal_limit.json — thin == limit PASSES (strict <)
  equal: {
    chip: { x0: 0, y0: 0, x1: 8, y1: 10 },
    sliderLayer: "M1",
    shapes: [S("E", "M1", 0, 0, 5, 3), S("F", "M1", 0, 5, 2, 9)],
    minWidth: { M1: 3 },
  },
  // examples/ex_area_pitfall.json — 1x100: area 100, thin 1 -> violates
  area: {
    chip: { x0: 0, y0: 0, x1: 2, y1: 100 },
    sliderLayer: "M1",
    shapes: [S("G", "M1", 0, 0, 1, 100)],
    minWidth: { M1: 3 },
  },
  // examples/ex_per_layer.json — each shape judged by its OWN layer's limit only
  perlayer: {
    chip: { x0: 0, y0: 0, x1: 16, y1: 6 },
    sliderLayer: "M2",
    shapes: [S("P", "M1", 0, 0, 4, 4), S("Q", "M2", 10, 0, 14, 4)],
    minWidth: { M1: 3, M2: 5 },
  },
  // examples/ex_no_rule.json — a layer without a min_width rule is skipped
  norule: {
    chip: { x0: 0, y0: 0, x1: 12, y1: 6 },
    sliderLayer: "M1",
    shapes: [S("R", "M3", 0, 0, 1, 1), S("S", "M1", 10, 0, 11, 5)],
    minWidth: { M1: 3 },
  },
  // examples/ex_input_order.json — marker list order = input shape order
  order: {
    chip: { x0: 0, y0: 0, x1: 14, y1: 6 },
    sliderLayer: "M1",
    shapes: [S("Z", "M1", 0, 0, 1, 5), S("Y", "M1", 10, 0, 12, 2)],
    minWidth: { M1: 3 },
  },
  // examples/ex_limit_flip.json — min_width M1 = 5 flips A and B to violations
  limitflip: {
    chip: { x0: 0, y0: 0, x1: 24, y1: 16 },
    sliderLayer: "M1",
    shapes: [S("A", "M1", 2, 2, 10, 6), S("B", "M1", 11, 2, 15, 5), S("D", "M1", 18, 2, 19, 8)],
    minWidth: { M1: 5 },
  },
};

export const INSTANCE_IDS = Object.keys(INSTANCES);

export function cloneShapes(shapes) {
  return shapes.map((s) => ({ ...s }));
}

// ---------------- the written rules (checker docstring rules 1-8) ----------------

/** Rule 2: w = x1 - x0. */
export function width(s) {
  return s.x1 - s.x0;
}

/** Rule 2: h = y1 - y0. */
export function height(s) {
  return s.y1 - s.y0;
}

/** Rule 2: region thinness min(w, h) — NOT area (a 1x100 shape has area 100 but thin 1). */
export function thin(s) {
  return Math.min(width(s), height(s));
}

/**
 * Rules 1, 3, 4, 5, 6, 7: all width markers, per shape in input order; optional layer
 * filter; skip layers without a min_width rule; marker only when thin < limit (strict —
 * equality passes); marker schema {type:"width", layer, shapes:[id], value:thin, limit}.
 */
export function matchWidth(shapes, minWidth, layer = null) {
  const markers = [];
  for (const s of shapes) {
    if (layer && s.layer !== layer) continue;
    const limit = minWidth[s.layer];
    if (limit == null) continue;
    const t = thin(s);
    if (t < limit) {
      markers.push({ type: "width", layer: s.layer, shapes: [s.id], value: t, limit });
    }
  }
  return markers;
}

// ---------------- view functions (the pedagogy widgets are pure views of these) ----------------

/**
 * Every shape in input order (optionally filtered to one layer): w, h, thin, the shape's
 * OWN layer limit, and the verdict ("violation" | "pass" | "skipped"). The per-shape
 * trace table.
 */
export function shapeTrace(shapes, minWidth, layer = null) {
  const rows = [];
  for (const s of shapes) {
    if (layer && s.layer !== layer) continue;
    const w = width(s);
    const h = height(s);
    const t = Math.min(w, h);
    const limit = minWidth[s.layer] ?? null;
    const verdict = limit == null ? "skipped" : t < limit ? "violation" : "pass";
    rows.push({ id: s.id, layer: s.layer, w, h, thin: t, limit, verdict });
  }
  return rows;
}

/**
 * The match replayed one shape at a time (the replay stepper). Step k holds the shape
 * examined at step k, its thin/limit/verdict, and the markers accumulated so far; the
 * final step's markers equal matchWidth (tests assert it).
 */
export function matchPrefixes(shapes, minWidth, layer = null) {
  const rows = shapeTrace(shapes, minWidth, layer);
  const steps = [{ k: 0, shape: null, thin: null, limit: null, verdict: null, markers: [] }];
  const markers = [];
  rows.forEach((r, idx) => {
    if (r.verdict === "violation") {
      markers.push({ type: "width", layer: r.layer, shapes: [r.id], value: r.thin, limit: r.limit });
    }
    steps.push({
      k: idx + 1,
      shape: r.id,
      thin: r.thin,
      limit: r.limit,
      verdict: r.verdict,
      markers: markers.map((m) => ({ ...m, shapes: [...m.shapes] })),
    });
  });
  return steps;
}

/**
 * The min_width trade-off slider view: markers on `layer` at the rule limit vs at the
 * slider limit, the shapes whose verdict FLIPS between the two (the live badge names
 * them), and how many of the layer's shapes pass at the slider limit (the winner count).
 */
export function limitScan(shapes, minWidth, layer, sliderLimit) {
  const ruleLimit = minWidth[layer] ?? null;
  const atRule = matchWidth(shapes, minWidth, layer);
  const sliderRules = { ...minWidth, [layer]: sliderLimit };
  const atSlider = matchWidth(shapes, sliderRules, layer);
  const traceSlider = shapeTrace(shapes, sliderRules, layer);
  const flips = [];
  if (ruleLimit != null) {
    for (const r of shapeTrace(shapes, minWidth, layer)) {
      if (r.limit == null) continue;
      const atR = r.thin < ruleLimit;
      const atS = r.thin < sliderLimit;
      if (atR !== atS) flips.push({ id: r.id, thin: r.thin, atRule: atR, atSlider: atS });
    }
  }
  return {
    layer,
    ruleLimit,
    sliderLimit,
    countRule: atRule.length,
    countSlider: atSlider.length,
    markersRule: atRule,
    markersSlider: atSlider,
    flips,
    nShapes: traceSlider.length,
    nPassSlider: traceSlider.filter((r) => r.verdict === "pass").length,
  };
}

/**
 * The live rule checklist for one shape: each pipeline stage as a true/false flag
 * (layer has a rule -> thin measured -> thin < limit).
 */
export function shapeChecklist(shapes, minWidth, id) {
  const s = shapes.find((x) => x.id === id);
  if (!s) return null;
  const w = width(s);
  const h = height(s);
  const t = Math.min(w, h);
  const limit = minWidth[s.layer] ?? null;
  return {
    id,
    layer: s.layer,
    w,
    h,
    thin: t,
    limit,
    hasRule: limit != null,
    underLimit: limit != null && t < limit,
  };
}

// ---------------- canvas mapping (pure; mirrors worldToScreen in pattern-matching-core.js) ----------------

export const CANVAS_PAD = 28;

export function canvasTransform(chip, W, H) {
  const sx = (W - 2 * CANVAS_PAD) / (chip.x1 - chip.x0);
  const sy = (H - 2 * CANVAS_PAD) / (chip.y1 - chip.y0);
  const s = Math.min(sx, sy);
  const ox = CANVAS_PAD + ((W - 2 * CANVAS_PAD) - s * (chip.x1 - chip.x0)) / 2;
  const oy = CANVAS_PAD + ((H - 2 * CANVAS_PAD) - s * (chip.y1 - chip.y0)) / 2;
  return { s, ox, oy };
}

/** chip coords -> CSS-pixel point inside the canvas (same mapping the core draws with). */
export function chipToCanvas(chip, x, y, W, H) {
  const t = canvasTransform(chip, W, H);
  return { px: t.ox + (x - chip.x0) * t.s, py: t.oy + (chip.y1 - y) * t.s };
}

// ---------------- lab state and learner actions ----------------

/**
 * Lab state. Flags:
 *  - acted:    set by any genuine learner action (measure / record / clear) since the
 *              last reset — the userActed gate every challenge check requires
 *  - revealed: sticky once the study Reveal is used; only Reset/Start clears it
 *  - dirty:    sticky once any learner action happens after the study reveal
 *  - measured: log of every completed shape measurement (verdict included)
 *  - markers:  the LEARNER-RECORDED marker list — the only build artifact checks read
 * Challenges require noStudy (!revealed && !dirty) AND acted AND their specific state.
 * Nothing passes on page load, on Start (preset) or from the study reveal.
 */
export function createState(instanceId = "canonical") {
  const s = {
    instanceId,
    shapes: null,
    chip: null,
    sliderLayer: null,
    minWidth: null,
    measurement: null,
    measured: [],
    markers: [],
    acted: false,
    revealed: false,
    dirty: false,
    clears: 0,
  };
  resetState(s, instanceId);
  return s;
}

export function resetState(s, instanceId = s.instanceId) {
  const inst = INSTANCES[instanceId];
  if (!inst) throw new Error(`unknown instance ${instanceId}`);
  s.instanceId = instanceId;
  s.shapes = cloneShapes(inst.shapes);
  s.chip = { ...inst.chip };
  s.sliderLayer = inst.sliderLayer;
  s.minWidth = { ...inst.minWidth };
  s.measurement = null;
  s.measured = [];
  s.markers = [];
  s.acted = false;
  s.revealed = false;
  s.dirty = false;
  s.clears = 0;
}

/**
 * Learner measures one shape (canvas click or shape button). The measurer verdict is
 * stored in state.measurement and logged in state.measured. Verdicts:
 *  "skipped"   — the shape's layer has no min_width rule: skipped
 *  "pass"      — thin >= limit (equality passes): no marker
 *  "violation" — thin < limit: a marker the learner may record
 */
export function measureShape(s, id) {
  if (!s.shapes.some((x) => x.id === id)) return false;
  s.acted = true;
  if (s.revealed) s.dirty = true;
  const c = shapeChecklist(s.shapes, s.minWidth, id);
  const verdict = c.limit == null ? "skipped" : c.thin < c.limit ? "violation" : "pass";
  s.measurement = { id, layer: c.layer, w: c.w, h: c.h, thin: c.thin, limit: c.limit, verdict };
  s.measured.push({ ...s.measurement });
  return true;
}

/**
 * Learner records the marker for the current measurement. Only a "violation" measurement
 * can be recorded; the marker's layer/value/limit come from the model's measurement (the
 * learner never types numbers). Recording the same shape twice is refused (no duplicates).
 */
export function recordMarker(s) {
  s.acted = true;
  if (s.revealed) s.dirty = true;
  const m = s.measurement;
  if (!m || m.verdict !== "violation") return false;
  const marker = { type: "width", layer: m.layer, shapes: [m.id], value: m.thin, limit: m.limit };
  const dup = s.markers.some((x) => x.layer === marker.layer && x.shapes[0] === marker.shapes[0]);
  if (dup) return false;
  s.markers.push(marker);
  return true;
}

/** Learner clears the recorded marker list (a genuine edit; counted for the checks). */
export function clearMarkers(s) {
  s.acted = true;
  if (s.revealed) s.dirty = true;
  s.markers = [];
  s.clears += 1;
}

/** Study reveal: show the golden markers; taints the attempt until Reset/Start. */
export function applyReveal(s) {
  s.revealed = true;
  s.dirty = true;
}

// ---------------- challenges (pure checks; texts live in single-layer-region-strings.js) ----------------

function normMarkers(ms) {
  return ms.map((m) => [m.type, m.layer, [...m.shapes], m.value, m.limit]);
}

/** Ordered deep-equal of two marker lists (parity compares ordered lists, never sets). */
export function markersEqual(a, b) {
  return JSON.stringify(normMarkers(a)) === JSON.stringify(normMarkers(b));
}

const noStudy = (s) => !s.revealed && !s.dirty;
const meas = (s, id) => s.measured.find((m) => m.id === id);
const golden = (s) => matchWidth(s.shapes, s.minWidth, null);
const allMeasured = (s, ids) => ids.every((id) => meas(s, id));

/**
 * 10 challenges (2 Intro / 4 Practice / 4 Stretch). Every check requires the userActed
 * gate (s.acted), a clean state (no study reveal) and learner-produced state: a
 * measurement the learner made, or the learner-recorded marker list deep-equal to the
 * model-computed golden. Nothing passes on load, on Start, from a preset or from the
 * study reveal; setup() only resets the state — it never measures or records anything.
 * All numbers are the checker's script numbers (width_check.py tables and limit scan).
 */
export const CHALLENGES = [
  {
    id: "measure-d",
    level: "Initiation",
    instance: "canonical",
    check: (s) => {
      const m = meas(s, "D");
      return noStudy(s) && s.acted && !!m && m.verdict === "violation" && m.thin === 1 && m.limit === 3;
    },
  },
  {
    id: "measure-b-equality",
    level: "Initiation",
    instance: "canonical",
    check: (s) => {
      const m = meas(s, "B");
      return noStudy(s) && s.acted && !!m && m.verdict === "pass" && m.thin === 3 && m.limit === 3;
    },
  },
  {
    id: "record-d",
    level: "Pratique",
    instance: "canonical",
    check: (s) => noStudy(s) && s.acted && !!meas(s, "D") && markersEqual(s.markers, golden(s)),
  },
  {
    id: "golden-all-shapes",
    level: "Pratique",
    instance: "canonical",
    check: (s) =>
      noStudy(s) && s.acted && allMeasured(s, ["A", "B", "D", "C", "V"]) && markersEqual(s.markers, golden(s)),
  },
  {
    id: "equal-limit",
    level: "Pratique",
    instance: "equal",
    check: (s) => {
      const e = meas(s, "E");
      const f = meas(s, "F");
      return (
        noStudy(s) &&
        s.acted &&
        !!e &&
        e.verdict === "pass" &&
        e.thin === 3 &&
        e.limit === 3 &&
        !!f &&
        f.verdict === "violation" &&
        markersEqual(s.markers, golden(s))
      );
    },
  },
  {
    id: "area-pitfall",
    level: "Pratique",
    instance: "area",
    check: (s) => {
      const m = meas(s, "G");
      return (
        noStudy(s) &&
        s.acted &&
        !!m &&
        m.verdict === "violation" &&
        m.w === 1 &&
        m.h === 100 &&
        m.thin === 1 &&
        markersEqual(s.markers, golden(s))
      );
    },
  },
  {
    id: "per-layer",
    level: "Approfondissement",
    instance: "perlayer",
    check: (s) => {
      const p = meas(s, "P");
      const q = meas(s, "Q");
      return (
        noStudy(s) &&
        s.acted &&
        !!p &&
        p.verdict === "pass" &&
        p.thin === 4 &&
        p.limit === 3 &&
        !!q &&
        q.verdict === "violation" &&
        q.thin === 4 &&
        q.limit === 5 &&
        markersEqual(s.markers, golden(s))
      );
    },
  },
  {
    id: "no-rule-skip",
    level: "Approfondissement",
    instance: "norule",
    check: (s) => {
      const r = meas(s, "R");
      const sm = meas(s, "S");
      return (
        noStudy(s) &&
        s.acted &&
        !!r &&
        r.verdict === "skipped" &&
        r.limit === null &&
        !!sm &&
        sm.verdict === "violation" &&
        markersEqual(s.markers, golden(s))
      );
    },
  },
  {
    id: "input-order",
    level: "Approfondissement",
    instance: "order",
    check: (s) => noStudy(s) && s.acted && allMeasured(s, ["Z", "Y"]) && markersEqual(s.markers, golden(s)),
  },
  {
    id: "limit-flip",
    level: "Approfondissement",
    instance: "limitflip",
    check: (s) =>
      noStudy(s) && s.acted && allMeasured(s, ["A", "B", "D"]) && markersEqual(s.markers, golden(s)),
  },
];

export const CHALLENGE_IDS = CHALLENGES.map((c) => c.id);
