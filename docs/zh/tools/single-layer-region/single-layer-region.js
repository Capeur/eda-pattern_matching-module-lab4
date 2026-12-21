/**
 * single-layer-region.js — UI for the Lab 04 "Single-layer region (width)" browser lab.
 * This file only renders and wires events: every rule, state and challenge check lives in
 * the pure model single-layer-region-lab-model.js, every label in
 * single-layer-region-strings.js. Shared chrome (createChallengeLab / el / metricsBlock)
 * and the canvas drawing (drawPatternMatching / hitShape) are imported read-only from
 * platform/assets/. The shared interactive pattern lab framework is deliberately NOT used:
 * it injects other labs' widgets and a shared goldens line into the page (Gate 0 section 3b).
 *
 * The five pedagogy widgets below are PURE VIEWS of the model: their controls (slider,
 * stepper) only change UI-only variables and never touch the challenge state — tests assert
 * the state is byte-identical before and after operating every widget.
 */

import { createChallengeLab, el, metricsBlock } from "../../assets/clustering-ui.js";
import { drawPatternMatching, hitShape } from "../../assets/pattern-matching-core.js";
import * as M from "./single-layer-region-lab-model.js";
import { STRINGS, DEFAULT_LANG } from "./single-layer-region-strings.js";

const LANG = new URLSearchParams(location.search).get("lang") === "fr" ? "fr" : DEFAULT_LANG;
const S = STRINGS[LANG];

/** Fill a "{placeholder}" template from a map (numbers come from the model, not the strings). */
const fill = (tpl, map) => String(tpl).replace(/\{(\w+)\}/g, (_, k) => (map[k] != null ? map[k] : ""));

function escHtml(s) {
  return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

const root = document.getElementById("lab-root");
const state = M.createState("canonical");

// UI-only view state for the pedagogy widgets (never part of the challenge state)
let sliderLimit = null; // min_width trade-off slider value (null = the instance's rule limit)
let replayStep = 0; // match replay stepper position
let lastInstance = state.instanceId;
let labCtx = null;
let replayTimer = 0;

function viewLine() {
  if (state.revealed) return S.view.revealed;
  if (state.dirty) return S.view.dirty;
  return S.view.yours;
}

function markerListText(markers) {
  return markers.map((m) => `${m.shapes[0]} (v${m.value}, l${m.limit})`).join(", ");
}

/* ---------------- interactive pedagogy widgets (pure views of the model) ----------------
 * min_width trade-off slider with a live winner badge · per-shape trace table · match
 * replay stepper · live rule checklist · forbidden zones on the canvas (the min_width
 * square each shape must cover, its missing shortfall hatched, no-rule layers excluded).
 * All strings come from S.widgets. */

const WIDGET_CSS = `
.lab-widgets { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 12px; margin-top: 14px; }
.lab-widgets .widget { min-width: 0; }
.lab-widgets .panel-body { padding: 10px 12px; }
.limit-row { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.limit-row input[type="range"] { flex: 1 1 140px; min-width: 120px; }
.limit-val { font-family: var(--mono, ui-monospace, monospace); font-weight: 700; }
.wline { margin: 6px 0 0; font-size: 0.92rem; }
.winner { display: inline-block; margin-top: 8px; padding: 4px 10px; border-radius: 999px; font-weight: 700; border: 2px solid var(--accent, #0f6b5c); color: var(--accent, #0f6b5c); }
.rule-bar { display: flex; flex-wrap: wrap; gap: 6px; }
.rule { padding: 3px 10px; border-radius: 999px; border: 1.5px solid var(--line, #d5cdc0); font-family: var(--mono, ui-monospace, monospace); font-size: 0.8rem; font-weight: 700; }
.rule.ok { border-color: var(--ok, #1f7a4c); color: var(--ok, #1f7a4c); }
.rule.bad { border-color: var(--err, #a33b3b); color: var(--err, #a33b3b); text-decoration: line-through; }
.replay-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 8px; }
.replay-label { font-size: 0.92rem; margin: 6px 0 0; }
.lab-widgets details.widget > summary { cursor: pointer; font-weight: 700; padding: 10px 12px; }
.trace-table { border-collapse: collapse; width: 100%; font-size: 0.85rem; margin-top: 8px; display: block; overflow-x: auto; }
.trace-table th, .trace-table td { border-bottom: 1px solid var(--line, #d5cdc0); padding: 3px 8px; text-align: left; vertical-align: top; }
.trace-table td.v-violation { color: var(--err, #a33b3b); font-weight: 700; }
.trace-table td.v-pass { color: var(--ok, #1f7a4c); }
`;

function injectWidgetStyles() {
  if (document.getElementById("lab-widget-styles")) return;
  const s = document.createElement("style");
  s.id = "lab-widget-styles";
  s.textContent = WIDGET_CSS;
  document.head.appendChild(s);
}

/** Hatched, dashed-border rectangle (shortfall zone or no-rule shape) on the canvas. */
function hatchRect(g, x, y, w, h, dpr, color, tag) {
  if (w <= 0 || h <= 0) return;
  g.save();
  g.beginPath();
  g.rect(x, y, w, h);
  g.clip();
  g.strokeStyle = color.replace(/[\d.]+\)$/, "0.45)");
  g.lineWidth = 1.4 * dpr;
  for (let d = -h; d < w + h; d += 7 * dpr) {
    g.beginPath();
    g.moveTo(x + d, y + h);
    g.lineTo(x + d + h, y);
    g.stroke();
  }
  g.restore();
  g.strokeStyle = color;
  g.lineWidth = 2 * dpr;
  g.setLineDash([6 * dpr, 4 * dpr]);
  g.strokeRect(x, y, w, h);
  g.setLineDash([]);
  if (tag) {
    g.fillStyle = color;
    g.font = `700 ${Math.max(10, 11 * dpr)}px sans-serif`;
    g.textAlign = "left";
    g.textBaseline = "top";
    g.fillText(tag, x + 4 * dpr, y + 3 * dpr);
  }
}

/**
 * Forbidden zones, drawn over the core's drawing. For every shape whose layer has a
 * min_width rule: the dashed limit×limit square the shape must cover (anchored at its
 * lower-left corner), with the missing shortfall hatched red and tagged — a shape that
 * cannot cover its square violates. Shapes on layers without a rule are hatched gray and
 * tagged as skipped. Pure view: reads state.shapes / state.minWidth, never mutates.
 */
function drawForbiddenZones(canvas) {
  if (!canvas) return;
  const g = canvas.getContext("2d");
  const rect = canvas.getBoundingClientRect();
  if (!rect.width) return;
  const dpr = canvas.width / rect.width;
  const W = canvas.clientWidth;
  const H = canvas.clientHeight;
  const chip = state.chip;
  const toPx = (x, y) => {
    const p = M.chipToCanvas(chip, x, y, W, H);
    return { x: p.px * dpr, y: p.py * dpr };
  };
  const clipX = (x) => Math.max(chip.x0, Math.min(chip.x1, x));
  const clipY = (y) => Math.max(chip.y0, Math.min(chip.y1, y));
  for (const s of state.shapes) {
    const limit = state.minWidth[s.layer];
    if (limit == null) {
      const a = toPx(s.x0, s.y1);
      const b = toPx(s.x1, s.y0);
      hatchRect(g, a.x, a.y, b.x - a.x, b.y - a.y, dpr, "rgba(108, 117, 125, 0.95)", S.widgets.zone.noRuleTag);
      continue;
    }
    // dashed limit×limit reference square at the shape's lower-left corner (clipped to chip)
    const qx0 = clipX(s.x0);
    const qx1 = clipX(s.x0 + limit);
    const qy0 = clipY(s.y0);
    const qy1 = clipY(s.y0 + limit);
    if (qx1 > qx0 && qy1 > qy0) {
      const a = toPx(qx0, qy1);
      const b = toPx(qx1, qy0);
      g.save();
      g.strokeStyle = "rgba(224, 159, 62, 0.95)";
      g.lineWidth = 1.5 * dpr;
      g.setLineDash([5 * dpr, 4 * dpr]);
      g.strokeRect(a.x, a.y, b.x - a.x, b.y - a.y);
      g.restore();
    }
    // shortfall = square minus shape: right strip (w < limit) + top strip (h < limit)
    const shortfall = [];
    if (s.x1 < s.x0 + limit) shortfall.push([s.x1, s.y0, s.x0 + limit, s.y0 + limit]);
    if (s.y1 < s.y0 + limit) shortfall.push([s.x0, s.y1, Math.min(s.x1, s.x0 + limit), s.y0 + limit]);
    shortfall.forEach(([x0, y0, x1, y1], i) => {
      const cx0 = clipX(x0);
      const cx1 = clipX(x1);
      const cy0 = clipY(y0);
      const cy1 = clipY(y1);
      if (cx1 <= cx0 || cy1 <= cy0) return;
      const a = toPx(cx0, cy1);
      const b = toPx(cx1, cy0);
      hatchRect(
        g, a.x, a.y, b.x - a.x, b.y - a.y, dpr,
        "rgba(188, 71, 73, 0.95)",
        i === 0 ? fill(S.widgets.zone.shortTag, { limit }) : null
      );
    });
  }
}

function limitPanel() {
  const w = S.widgets.limit;
  const layer = state.sliderLayer;
  const ruleLimit = state.minWidth[layer];
  const slider = sliderLimit ?? ruleLimit;
  const scan = M.limitScan(state.shapes, state.minWidth, layer, slider);
  const listRule = scan.markersRule.length ? markerListText(scan.markersRule) : w.listNone;
  const listSlider = scan.markersSlider.length ? markerListText(scan.markersSlider) : w.listNone;
  const flips = scan.flips
    .map((f) =>
      fill(f.atRule ? w.flipToPass : w.flipToViolation, {
        id: f.id,
        thin: f.thin,
        rule: scan.ruleLimit,
        slider,
      })
    )
    .join("; ");
  const badge = scan.flips.length
    ? fill(w.badgeFlip, { flips, slider, nPass: scan.nPassSlider, n: scan.nShapes, layer })
    : fill(w.badgeSame, { rule: scan.ruleLimit, slider, nPass: scan.nPassSlider, n: scan.nShapes, layer });
  const panel = el("div", { className: "panel widget", id: "lab-limit" });
  panel.innerHTML = `
    <div class="panel-head"><h2>${escHtml(fill(w.title, { layer }))}</h2></div>
    <div class="panel-body">
      <div class="limit-row">
        <label for="limit-slider">${escHtml(w.slider)}</label>
        <input type="range" id="limit-slider" min="1" max="10" step="1" value="${slider}">
        <span class="limit-val" id="limit-val">${escHtml(fill(w.value, { layer, slider }))}</span>
        <button type="button" class="btn btn-ghost" id="limit-quick">${escHtml(fill(w.quick, { rule: ruleLimit }))}</button>
      </div>
      <p class="wline" id="limit-rule-line">${escHtml(fill(w.ruleLine, { rule: scan.ruleLimit, count: scan.countRule, layer, list: listRule }))}</p>
      <p class="wline" id="limit-slider-line">${escHtml(fill(w.sliderLine, { slider, count: scan.countSlider, layer, list: listSlider }))}</p>
      <span class="winner" id="limit-badge">${escHtml(badge)}</span>
    </div>`;
  panel.querySelector("#limit-slider").addEventListener("input", (e) => {
    sliderLimit = +e.target.value;
    labCtx.rerender();
  });
  panel.querySelector("#limit-quick").addEventListener("click", () => {
    sliderLimit = null;
    labCtx.rerender();
  });
  return panel;
}

function tracePanel() {
  const w = S.widgets.trace;
  const rows = M.shapeTrace(state.shapes, state.minWidth, null);
  const trs = rows
    .map(
      (r) =>
        `<tr><td><b>${escHtml(r.id)}</b></td>` +
        `<td>${escHtml(r.layer)}</td>` +
        `<td>${r.w}</td><td>${r.h}</td><td>${r.thin}</td>` +
        `<td>${r.limit == null ? escHtml(w.limitNone) : r.limit}</td>` +
        `<td class="v-${escHtml(r.verdict)}">${escHtml(w.verdicts[r.verdict] || r.verdict)}</td></tr>`
    )
    .join("");
  const panel = el("details", { className: "panel widget", id: "lab-trace" });
  panel.innerHTML = `
    <summary>${escHtml(w.title)}</summary>
    <div class="panel-body">
      <table class="trace-table" id="trace-table"><thead><tr>
        <th>${escHtml(w.shape)}</th><th>${escHtml(w.layer)}</th><th>${escHtml(w.w)}</th>
        <th>${escHtml(w.h)}</th><th>${escHtml(w.thin)}</th><th>${escHtml(w.limit)}</th>
        <th>${escHtml(w.verdict)}</th>
      </tr></thead><tbody>${trs}</tbody></table>
    </div>`;
  return panel;
}

function replayPanel() {
  const w = S.widgets.replay;
  const steps = M.matchPrefixes(state.shapes, state.minWidth, null);
  replayStep = Math.max(0, Math.min(steps.length - 1, replayStep));
  const st = steps[replayStep];
  const n = steps.length - 1;
  let label;
  if (st.k === 0) {
    label = fill(w.step0, { n });
  } else {
    const what =
      st.verdict === "violation"
        ? fill(w.whatViolation, { thin: st.thin, limit: st.limit })
        : st.verdict === "pass"
          ? fill(w.whatPass, { thin: st.thin, limit: st.limit })
          : fill(w.whatSkipped, { layer: state.shapes.find((x) => x.id === st.shape).layer });
    label = fill(w.step, { k: st.k, n, id: st.shape, what, m: st.markers.length });
  }
  const panel = el("div", { className: "panel widget", id: "lab-replay" });
  panel.innerHTML = `
    <div class="panel-head"><h2>${escHtml(w.title)}</h2></div>
    <div class="panel-body">
      <p class="replay-label" id="replay-label">${escHtml(label)}</p>
      <div class="replay-row">
        <button type="button" class="btn btn-ghost" id="replay-prev">${escHtml(w.prev)}</button>
        <button type="button" class="btn btn-ghost" id="replay-next">${escHtml(w.next)}</button>
        <button type="button" class="btn btn-secondary" id="replay-play">${escHtml(w.play)}</button>
      </div>
    </div>`;
  panel.querySelector("#replay-prev").addEventListener("click", () => {
    replayStep = Math.max(0, replayStep - 1);
    labCtx.rerender();
  });
  panel.querySelector("#replay-next").addEventListener("click", () => {
    replayStep = Math.min(steps.length - 1, replayStep + 1);
    labCtx.rerender();
  });
  panel.querySelector("#replay-play").addEventListener("click", () => {
    clearInterval(replayTimer);
    replayStep = 0;
    labCtx.rerender();
    replayTimer = setInterval(() => {
      replayStep += 1;
      if (replayStep >= steps.length - 1) {
        replayStep = steps.length - 1;
        clearInterval(replayTimer);
      }
      labCtx.rerender();
    }, 800);
  });
  return panel;
}

function rulesPanel() {
  const w = S.widgets.rules;
  const m = state.measurement;
  const panel = el("div", { className: "panel widget", id: "lab-rules" });
  let body;
  if (!m) {
    body = `<p class="wline" id="rule-idle">${escHtml(w.idle)}</p>`;
  } else {
    const c = M.shapeChecklist(state.shapes, state.minWidth, m.id);
    const defs = [
      ["RULE", c.hasRule, fill(w.titles.RULE, { layer: c.layer })],
      ["THIN", true, fill(w.titles.THIN, { w: c.w, h: c.h, thin: c.thin })],
      [
        "LIMIT",
        c.underLimit,
        c.limit == null ? w.titles.LIMIT_NONE : fill(w.titles.LIMIT, { thin: c.thin, limit: c.limit }),
      ],
    ];
    const badges = defs
      .map(([k, ok, title]) => {
        const word = ok ? w.ok : w.bad;
        return `<span class="rule ${ok ? "ok" : "bad"}" title="${escHtml(title)}">${escHtml(w.badges[k])} — ${escHtml(word)}</span>`;
      })
      .join("");
    body = `<div class="rule-bar" id="rule-bar">${badges}</div>`;
  }
  panel.innerHTML = `
    <div class="panel-head"><h2>${escHtml(w.title)}</h2></div>
    <div class="panel-body">${body}</div>`;
  return panel;
}

function renderWidgets(ctx) {
  injectWidgetStyles();
  const old = root.querySelector("#lab-widgets");
  if (old) old.remove(); // the shared chrome re-calls renderWorkspace on resize without clearing root
  const host = el("div", { className: "lab-widgets", id: "lab-widgets" });
  host.append(limitPanel(), tracePanel(), replayPanel(), rulesPanel());
  root.append(host);
}

labCtx = createChallengeLab(root, {
  starterButtonLabel: S.starterButton,
  idlePromptHtml: S.idlePrompt,
  starterHtml: fill(S.starterNote, {
    bridge: S.introBridge,
    hook: S.handoffHook,
    markerRef: S.markerRef,
    chipW: M.INSTANCES.canonical.chip.x1 - M.INSTANCES.canonical.chip.x0,
    chipH: M.INSTANCES.canonical.chip.y1 - M.INSTANCES.canonical.chip.y0,
    shapeList: M.INSTANCES.canonical.shapes.map((s) => `${s.id}/${s.layer}`).join(", "),
  }),
  loadStarter() {
    M.resetState(state, state.instanceId);
  },
  challenges: M.CHALLENGES.map((ch) => {
    const t = S.challenges[ch.id];
    return {
      id: ch.id,
      title: t.title,
      level: ch.level,
      prompt: t.prompt,
      hint: t.hint,
      setup() {
        M.resetState(state, ch.instance);
      },
      check: () => ch.check(state),
    };
  }),
  extraActions(ctx) {
    const btns = [];
    for (const s of state.shapes) {
      btns.push(
        el("button", {
          className: "btn " + (state.measurement && state.measurement.id === s.id ? "btn-primary" : "btn-secondary"),
          type: "button",
          text: s.id,
          onClick: () => {
            M.measureShape(state, s.id);
            ctx.rerender();
          },
        })
      );
    }
    btns.push(
      el("button", {
        className: "btn btn-primary",
        type: "button",
        text: S.buttons.record,
        onClick: () => {
          M.recordMarker(state);
          ctx.rerender();
        },
      }),
      el("button", {
        className: "btn btn-ghost",
        type: "button",
        text: S.buttons.clear,
        onClick: () => {
          M.clearMarkers(state);
          ctx.rerender();
        },
      }),
      el("button", {
        className: "btn btn-secondary",
        type: "button",
        text: S.buttons.reset,
        onClick: () => {
          M.resetState(state, state.instanceId);
          ctx.rerender();
        },
      }),
      el("button", {
        className: "btn btn-ghost",
        type: "button",
        text: S.buttons.reveal,
        onClick: () => {
          M.applyReveal(state);
          ctx.rerender();
        },
      })
    );
    return btns;
  },
  renderWorkspace(ctx) {
    if (state.instanceId !== lastInstance) {
      lastInstance = state.instanceId;
      sliderLimit = null;
      replayStep = 0;
    }
    drawPatternMatching(ctx.canvas, {
      shapes: state.shapes,
      chip: state.chip,
      selected: state.measurement ? state.measurement.id : null,
      highlight: [],
      markers: state.markers,
    });
    drawForbiddenZones(ctx.canvas);

    ctx.canvas.onclick = (ev) => {
      const id = hitShape(state.shapes, ctx.canvas, ev.clientX, ev.clientY, state.chip);
      if (id) {
        M.measureShape(state, id);
        ctx.rerender();
      }
    };

    const m = state.measurement;
    const lines = [
      fill(S.metrics.instance, {
        name: S.instances[state.instanceId],
        chipW: state.chip.x1 - state.chip.x0,
        chipH: state.chip.y1 - state.chip.y0,
        n: state.shapes.length,
        layer: state.sliderLayer,
        limit: state.minWidth[state.sliderLayer],
      }),
      m
        ? fill(S.metrics.measurement[m.verdict], {
            id: m.id,
            layer: m.layer,
            w: m.w,
            h: m.h,
            thin: m.thin,
            limit: m.limit,
          })
        : S.metrics.measurement.none,
      state.markers.length
        ? fill(S.metrics.markers, { n: state.markers.length, list: markerListText(state.markers) })
        : S.metrics.markersNone,
    ];
    if (state.revealed) {
      const golden = M.matchWidth(state.shapes, state.minWidth, null);
      lines.push(
        fill(S.metrics.goldenLine, {
          list: golden.length ? markerListText(golden) : S.metrics.markersNone,
        })
      );
    }
    lines.push(
      fill(S.metrics.view, { view: viewLine() }),
      fill(S.metrics.acted, { acted: state.acted ? S.metrics.actedYes : S.metrics.actedNo }),
      S.metrics.zoneNote,
      S.metrics.tip
    );
    ctx.metrics.innerHTML = "";
    ctx.metrics.append(metricsBlock(lines));
    renderWidgets(ctx);
  },
});

// Debug handle for the automated tests (read-only view of the state).
window.__lab = {
  state: () => ({
    instanceId: state.instanceId,
    shapes: M.cloneShapes(state.shapes),
    chip: { ...state.chip },
    sliderLayer: state.sliderLayer,
    minWidth: { ...state.minWidth },
    measurement: state.measurement ? { ...state.measurement } : null,
    measured: state.measured.map((x) => ({ ...x })),
    markers: state.markers.map((x) => ({ ...x, shapes: [...x.shapes] })),
    acted: state.acted,
    revealed: state.revealed,
    dirty: state.dirty,
    clears: state.clears,
  }),
  model: M,
  strings: S,
  ui: {
    get sliderLimit() {
      return sliderLimit;
    },
    get replayStep() {
      return replayStep;
    },
  },
};
