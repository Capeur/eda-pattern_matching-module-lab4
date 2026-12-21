"""Chinese text for the Lab 04 browser lab (single-layer region / width), except the strings module.

Every word the tool shows lives in platform/tools/single-layer-region/single-layer-region-strings.js. Its Chinese copy is
i18n/zh/single-layer-region-strings.js: build_site.py puts it in docs/zh/tools/single-layer-region/ in place of the English file,
after checking that both have the same keys and placeholders (tools/strings_shape.mjs).

What is left here are exact (file, English snippet, Chinese text) replacements for the page of the lab
(index.html), for the shared challenge chrome (assets/clustering-ui.js) and for the challenge level words
(tools/single-layer-region/single-layer-region-lab-model.js). If a snippet is no longer found
(the lab or the shared file changed in eda-learning), the build stops, so a half-translated lab is never published.

Paths are relative to docs/zh/. Challenge ids, CSS classes, shape letters (A-Z) and numbers stay as they are.
Vocabulary: layer=层, shape=图形, width=宽度, height=高度, thin=thin (kept), min_width=min_width (kept),
marker=标记, limit=限制, violation=违规, pass=通过, skipped=跳过, measurer=测量器, slider=滑块,
trace table=追踪表, replay=回放, checklist=检查清单, challenge=挑战, hint=提示, starter=初始状态,
record=记录, reveal=揭示. Course name: 用于 EDA 的版图模式匹配.
"""

LAB = "tools/single-layer-region/"
UI = "assets/clustering-ui.js"
MODEL = "tools/single-layer-region/single-layer-region-lab-model.js"

STRINGS = [
    # ---------------- page (index.html) ----------------
    (LAB + "index.html", "<title>Single-layer region (width) — EDA Algorithms Platform</title>",
     "<title>单层区域（宽度）— EDA Algorithms Platform</title>"),
    (LAB + "index.html", ">Skip to content<", ">跳到内容<"),
    (LAB + "index.html", '<div class="eyebrow">Interactive tool</div>', '<div class="eyebrow">交互式工具</div>'),
    (LAB + "index.html", "<h1>Single-layer region (width)</h1>", "<h1>单层区域（宽度）</h1>"),
    (LAB + "index.html",
     "Click a shape, read its width and height, record the markers — ten challenges, and nothing passes on load, from a preset or from the study reveal until you do it yourself.",
     "点击一个图形，读取其宽度和高度，记录标记 — 十个挑战；在您亲自完成之前，加载时、来自预设或来自学习揭示时，没有挑战会通过。"),

    # ---------------- shared challenge chrome (clustering-ui.js) ----------------
    (UI, 'statusText: "Idle"', 'statusText: "空闲"'),
    (UI, '"Challenge armed — act, then Check"', '"挑战已就绪 — 请操作，然后点击检查"'),
    (UI, '"Starter loaded (reference)"', '"已加载初始状态（参考）"'),
    (UI, '"Load a challenge with Start"', '"用「开始」加载一个挑战"'),
    (UI, 'setStatus("pass", "PASS")', 'setStatus("pass", "通过")'),
    (UI, '"Not yet — try again or show hint"', '"尚未通过 — 再试一次或显示提示"'),
    (UI, '"Load starter example"', '"加载初始示例"'),
    (UI, "<h2>Challenges</h2>", "<h2>挑战</h2>"),
    (UI, '${challenges.length} cleared</span>', '${challenges.length} 已完成</span>'),
    (UI, '<label for="lab-chal-sel">Pick one</label>', '<label for="lab-chal-sel">任选一个</label>'),
    (UI, '"Pick a challenge and click <strong>Start</strong>. The starter example above stays available as a reference — reload it anytime."',
     '"选择一个挑战并点击 <strong>开始</strong>。上方的初始示例始终可作为参考 — 可随时重新加载。"'),
    (UI, "<strong>Hint:</strong>", "<strong>提示：</strong>"),
    (UI, '"Restart" : "Start"', '"重新开始" : "开始"'),
    (UI, '"Hide hint" : "Show hint"', '"隐藏提示" : "显示提示"'),
    (UI, '"disabled"}>Check</button>', '"disabled"}>检查</button>'),
    (UI, ">Next challenge</button>", ">下一个挑战</button>"),
    (UI, ">Stop checking</button>", ">停止检查</button>"),
    (UI, 'el("h2", { text: "Graph" })', 'el("h2", { text: "图形" })'),
    (UI, 'el("h2", { text: "Reference / metrics" })', 'el("h2", { text: "参考 / 指标" })'),

    # ---------------- challenge level words (lab model) ----------------
    (MODEL, 'level: "Intro"', 'level: "入门"'),
    (MODEL, 'level: "Practice"', 'level: "练习"'),
    (MODEL, 'level: "Stretch"', 'level: "进阶"'),
]
