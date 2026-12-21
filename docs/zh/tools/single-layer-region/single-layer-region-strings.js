/**
 * single-layer-region-strings.js — Chinese copy of the Lab 04 "Single-layer
 * region (width)" lab. Pure data (no DOM, no logic): single-layer-region.js composes
 * the UI from these templates and fills the {placeholders} with numbers taken from
 * single-layer-region-lab-model.js, so every number on screen comes from running code,
 * never from a string. tests read this file too (node dump) to click the exact button
 * labels and to check that "en" and "zh" have the SAME SHAPE (same keys, recursively).
 *
 * Curriculum-map standing gates (CURRICULUM_MAP.md, Lab 04 row):
 *  (a) the lab OPENS with the Lab 03 intro bridge (introBridge, first line of starterNote);
 *  (b) zero overlap — Lab 03's pairwise rule and marker schema are referenced in one
 *      sentence each (introBridge, markerRef), never re-taught; no Lab 03 widget is rebuilt;
 *  (c) the lab CLOSES with the Lab 05 handoff hook (handoffHook, last line of starterNote);
 *  (d) N+1 ban — no later-lab concept words anywhere except inside the mandated
 *      introBridge / handoffHook (the tests grep for them after stripping those two).
 *
 * ZH vocabulary: layer (层), shape (图形), region (区域), width (宽度),
 * height (高度), thin (thin, kept — the Python API function is named thin),
 * min_width (min_width, kept — the rule key), marker (标记), limit (限制),
 * violation (违规), pass (通过), skipped (跳过), measurer (测量器),
 * slider (滑块), trace table (追踪表), replay (回放), checklist (检查清单),
 * record (记录), reveal (揭示), starter (初始状态), challenge (挑战), hint (提示).
 * Course name: 用于 EDA 的版图模式匹配.
 */

export const DEFAULT_LANG = "zh";

export const STRINGS = {
  zh: {
    starterButton: "重置工作区",
    idlePrompt:
      "选择一个挑战并点击 <strong>开始</strong>。点击芯片上的图形（或使用其按钮）来测量它们，记录标记 — 然后 <strong>检查</strong>。在您亲自完成之前没有挑战会通过：加载时、点击开始时、来自预设或来自学习揭示时，都没有挑战通过。",
    introBridge:
      "Lab 03 比较了成对图形之间的间距。本实验单独考察一个图形：一个其最小跨度低于 min_width 的区域。",
    handoffHook:
      "逐个检查每个图形是一项手工工作。Lab 05 用按位置排序的扫描线事件使其系统化。",
    markerRef:
      "标记模式与 Lab 03 引入的完全相同 — 在此复用，从不重新讲解。",
    starterNote:
      "<p><strong>你的任务：</strong>{bridge}</p><p>在这块芯片（{chipW}×{chipH}，图形 {shapeList}）上，每一层都保留自己的 min_width 限制。点击一个图形：测量器显示其宽度、高度、thin = min(w, h)，以及它相对自己所在层限制的判定结果。当 thin 低于限制时，记录标记 — 挑战检查的是<em>你</em>记录的标记，从不检查一个替你运行匹配的按钮。{markerRef}</p><p>{hook}</p>",
    buttons: {
      record: "记录标记",
      clear: "清除已记录的标记",
      reset: "重置为初始状态",
      reveal: "揭示标准答案（学习）",
    },
    view: {
      yours: "视图：你的测量和标记",
      revealed: "视图：标准答案已揭示（学习）— 重置为初始状态以清除",
      dirty: "视图：已使用学习视图 — 重置为初始状态以清除",
    },
    metrics: {
      instance: "实例：{name} · 芯片 {chipW}×{chipH} · {n} 个图形 · 滑块层 {layer}（min_width {limit}）",
      measurement: {
        none: "测量器：（尚未选择图形 — 点击一个）",
        violation: "测量器：{id}/{layer} · {w}×{h} · thin {thin} < 限制 {limit} — 违规（VIOLATION，记录它）",
        pass: "测量器：{id}/{layer} · {w}×{h} · thin {thin} ≥ 限制 {limit} — 通过（无需标记）",
        skipped: "测量器：{id}/{layer} · {w}×{h} · thin {thin} · 该层没有 min_width 规则 — 跳过",
      },
      markers: "已记录的标记：{n} — {list}",
      markersNone: "已记录的标记：0",
      goldenLine: "本实例的标准答案（仅供学习 — 不计入评分）：{list}",
      view: "{view}",
      acted: "自开始以来你的操作：{acted}",
      actedYes: "是",
      actedNo: "尚无",
      tip: "提示：点击芯片上的图形或使用其按钮测量 · 「记录标记」会保留违规图形 · 挑战只检查你自己的劳动成果",
      zoneNote:
        "画布：虚线方框 = 每个图形必须覆盖的 min_width 方框 · 红色斜线 = 缺失的部分 · 灰色斜线 = 没有规则的层",
    },
    widgets: {
      limit: {
        title: "min_width 权衡 — 拖动 {layer} 的限制",
        slider: "限制",
        value: "min_width[{layer}] = {slider}",
        quick: "返回 {rule}",
        ruleLine: "规则限制 {rule}：{layer} 上 {count} 个标记 — {list}",
        sliderLine: "滑块限制 {slider}：{layer} 上 {count} 个标记 — {list}",
        listNone: "无",
        badgeFlip: "实时徽章：{flips} — 在限制 {slider} 下，{layer} 上 {nPass}/{n} 通过",
        badgeSame: "实时徽章：{rule} 和 {slider} 之间没有图形翻转 — {layer} 上 {nPass}/{n} 通过",
        flipToPass: "{id}（thin {thin}）：在 {rule} 处违规 → 在 {slider} 处通过",
        flipToViolation: "{id}（thin {thin}）：在 {rule} 处通过 → 在 {slider} 处违规",
      },
      trace: {
        title: "图形追踪表 — 每个图形按输入顺序排列",
        shape: "图形",
        layer: "层",
        w: "w",
        h: "h",
        thin: "thin",
        limit: "限制",
        verdict: "判定",
        verdicts: { violation: "违规", pass: "通过", skipped: "跳过" },
        limitNone: "—",
      },
      replay: {
        title: "匹配回放 — 每次一个图形",
        prev: "← 上一个",
        next: "下一个 →",
        play: "回放",
        step0: "步骤 0/{n}：尚未处理任何图形 — 目前的标记：0",
        step: "步骤 {k}/{n}：图形 {id} — {what} — 目前的标记：{m}",
        whatViolation: "thin {thin} < {limit} → 标记",
        whatPass: "thin {thin} ≥ {limit} → 通过",
        whatSkipped: "{layer} 上没有规则 → 跳过",
      },
      rules: {
        title: "规则检查清单 — 测量器下的图形",
        idle: "点击一个图形以运行检查清单",
        badges: { RULE: "规则", THIN: "THIN", LIMIT: "限制" },
        titles: {
          RULE: "层 {layer} 有 min_width 规则",
          THIN: "thin = min({w}, {h}) = {thin}",
          LIMIT: "thin {thin} < 限制 {limit}",
          LIMIT_NONE: "没有 min_width 规则 — 跳过",
        },
        ok: "成立",
        bad: "不成立",
      },
      zone: {
        shortTag: "需要 {limit}×{limit}",
        noRuleTag: "没有规则 — 跳过",
      },
    },
    instances: {
      canonical: "标准芯片（来自 Lab 02）",
      equal: "相等陷阱",
      area: "面积陷阱（1×100）",
      perlayer: "每层限制",
      norule: "无规则层",
      order: "输入顺序",
      limitflip: "限制 5 变体",
    },
    challenges: {
      "measure-d": {
        title: "测量 D",
        prompt:
          "点击图形 D（在芯片上或通过其按钮）。测量器必须显示 D 宽 1、高 6，thin 1 低于 M1 的限制 3 — 违规。",
        hint: "D 覆盖 x 18–19 和 y 2–8：w = 1，h = 6，thin = min(1, 6) = 1。1 < 3，所以 D 违规。",
      },
      "measure-b-equality": {
        title: "测量 B — 相等通过",
        prompt:
          "点击图形 B。测量器必须显示 thin 3 对 M1 的限制 3 — 相等的情况下通过，无需标记。",
        hint: "B 覆盖 x 11–15 和 y 2–5：w = 4，h = 3，thin = 3。比较是严格的：3 < 3 不成立。",
      },
      "record-d": {
        title: "记录 D 的标记",
        prompt:
          "测量 D，然后点击「记录标记」。你记录的列表必须恰好包含一个标记：D，值 1，限制 3。",
        hint: "点击 D，然后点击「记录标记」。记录一个通过的图形什么也不会发生。",
      },
      "golden-all-shapes": {
        title: "测量全部五个图形",
        prompt:
          "测量每个图形 — A、B、D、C、V — 并只记录违规的那个。你的列表必须等于标准答案：一个标记，D 值 1，限制 3。",
        hint: "A thin 4，B thin 3，C thin 4（M2 限制 3），V thin 2（VIA 限制 2）都通过；只有 D 违规。",
      },
      "equal-limit": {
        title: "相等通过，低于失败",
        prompt:
          "在本实例中，测量 E 和 F。E 必须通过（thin 3 等于限制 3）；F 必须违规（thin 2）。只记录 F。",
        hint: "E 是 5×3 → thin 3 = 限制 → 通过。F 是 2×4 → thin 2 < 3 → 违规，值 2。",
      },
      "area-pitfall": {
        title: "看 thin，不是面积",
        prompt:
          "G 宽 1、高 100 — 面积 100。测量 G：测量器必须显示 thin 1（不是面积），即违规。记录该标记（值 1，限制 3）。",
        hint: "thin = min(w, h) = min(1, 100) = 1。面积是错误的度量：100 会通过，1 会违规。",
      },
      "per-layer": {
        title: "每个图形使用自己所在层的限制",
        prompt:
          "测量 P 和 Q — 两者都是 4×4。P（M1，限制 3）必须通过；Q（M2，限制 5）必须用 M2 自己的限制判定为违规。只记录 Q。",
        hint: "尺寸相同，层不同：P thin 4 ≥ M1 的 3，通过；Q thin 4 < M2 的 5，违规，值 4，限制 5。切勿把一层的限制应用到另一层的图形上。",
      },
      "no-rule-skip": {
        title: "没有规则，就没有标记",
        prompt:
          "R 位于 M3 上，M3 没有 min_width 规则。测量 R（跳过）和 S（违规），只记录 S。",
        hint: "R 所在层没有规则，所以即使 thin 是 1，R 也被跳过。S（M1）thin 1 < 3，违规。",
      },
      "input-order": {
        title: "标记顺序跟随图形列表",
        prompt:
          "按匹配器的顺序记录两个标记 — 列表中排在前面的图形先记录：Z，然后是 Y。Z 值 1，Y 值 2，限制都是 3。",
        hint: "测量 Z，记录；然后测量 Y，记录。先记录 Y 会通过不了顺序检查。",
      },
      "limit-flip": {
        title: "限制翻转判定结果",
        prompt:
          "在本实例中 M1 的限制是 5。测量 A、B 和 D，并按输入顺序记录全部三个：A 值 4，B 值 3，D 值 1，限制都是 5。",
        hint: "在限制 5 下，thin 4、3 和 1 都低于它。提高限制，更多图形会违规。",
      },
    },
  },
};
