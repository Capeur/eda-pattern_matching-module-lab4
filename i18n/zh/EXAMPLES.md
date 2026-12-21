# 示例 — Lab 04：单层区域（宽度）

**目标。** 给定命名图层上的矩形以及每个图层的 `min_width` 规则，**逐个图形**进行判定：当某个区域的最小跨度 `min(w, h)` 低于其图层的 `min_width` 时，产生一个**宽度标记**。Lab 03 比较成对图形的间距；本实验只看单个图形——这里不存在成对关系。在标准芯片（`examples/tiny_patterns.json`，Lab 02 中引入——正如你在那里看到的，每个矩形都有四条边）上，答案恰好是**一个**标记：在 **D** 上，值 **1**，限制 **3**。该标记使用与 Lab 03 间距标记相同的模式（`{type, layer, shapes, value, limit}`）——此处仅用一句话提及，绝不重新讲解。

以下所有内容都由检查器生成；你可以自己运行：

```bash
python3 examples/width_check.py --show        # every table, with full detail
python3 examples/width_check.py --vs-node     # + 0-DELTA parity vs the JS core
```

## API（需要实现的内容）

```python
def width(s) -> int:
    """w = s['x1'] - s['x0']."""

def height(s) -> int:
    """h = s['y1'] - s['y0']."""

def thin(s) -> int:
    """Region thinness: min(width(s), height(s)) — NOT the area."""

def match_width(shapes, min_width, layer=None) -> list[dict]:
    """All width markers (see the exact rules below); layer=None means all layers."""
```

图形是 `{"id", "layer", "x0", "y0", "x1", "y1"}` 字典（整数坐标——检查器拒绝非整数输入）。`min_width` 将图层名映射到限制，例如 `{"M1": 3, "M2": 3, "VIA": 2}`。用 `python3 examples/width_check.py --impl my_impl.py` 检查你的文件；缺失的函数报告为 `SKIP`。

## 精确规则

1. **一次一个图形。** 宽度是图形自身的固有属性；这里不存在成对关系。
2. **thin = min(w, h)**，其中 `w = x1 - x0`、`h = y1 - y0`。**不是面积**：一个 1×100 的图形面积为 100，但 thin 为 1，会违规。
3. **按图层查找限制。** `limit = min_width[shape["layer"]]`；图形**绝不**会被其他图层的限制判定。
4. **无规则，无标记。** 图层没有 `min_width` 条目的图形被跳过。
5. **严格比较。** 仅当 `thin < limit` 时产生标记；`thin == limit` **通过**（标准 B：thin 3 对 M1 的 3；V：thin 2 对 VIA 的 2）。
6. **标记模式。** `{"type": "width", "layer": layer, "shapes": [id], "value": thin, "limit": limit}`——与 Lab 03 间距标记相同的标记模式。
7. **输入图形顺序。** 标记按输入图形顺序输出；可选的 `layer` 过滤器将运行限制在单个图层。不存在平局打破：顺序就是输入顺序。
8. **整数坐标。** 非整数输入在开始时就被拒绝（标准实例仅含整数，这使 Python 和 JS 双子版本值相等）。

## 伪代码

```text
match_width(shapes, min_width, layer=None):
    markers = []
    for s in shapes, in input order:              # one shape at a time; no pairs
        if layer is not None and s.layer != layer: continue   # optional layer filter
        limit = min_width[s.layer]                # the shape's OWN layer limit
        if limit is missing: continue             # no rule -> skipped
        thin = min(s.x1 - s.x0, s.y1 - s.y0)      # NOT the area
        if thin < limit:                          # strict: thin == limit passes
            markers.append({type: "width", layer: s.layer,
                            shapes: [s.id], value: thin, limit: limit})
    return markers                                # input shape order; no tie-break
```

## 基准表（粘贴自 `python3 examples/width_check.py --show` 和 `--json`）

标准芯片（`tiny_patterns.json`）：A M1 (2,2)-(10,6) · B M1 (11,2)-(15,5) · D M1 (18,2)-(19,8) · C M2 (4,8)-(14,12) · V VIA (5,3)-(7,5)；`min_width` {M1: 3, M2: 3, VIA: 2}。

逐图形测量（追踪表，来自 `width_check.py --json` → `measurements`）：

| 图形 | 层 | w | h | thin = min(w,h) | 限制 | 判定 |
|---|---|---|---|---|---|---|
| A | M1 | 8 | 4 | 4 | 3 | 通过 |
| B | M1 | 4 | 3 | 3 | 3 | 通过（相等） |
| D | M1 | 1 | 6 | 1 | 3 | **违规** |
| C | M2 | 10 | 4 | 4 | 3 | 通过 |
| V | VIA | 2 | 2 | 2 | 2 | 通过（相等） |

| 表 | 预期 | 原因 |
|---|---|---|
| `match/canonical_all` | 恰好 1 个标记 `{type: width, layer: M1, shapes: [D], value: 1, limit: 3}` | 只有 D 违规（检查器 `func/thin_D`） |
| `match/canonical_m1` | 相同的单个 D 标记 | 图层过滤器 M1 |
| `match/canonical_m2` | `[]` | C（M2）thin 4 ≥ 3 |
| `match/canonical_via` | `[]` | V（VIA）thin 2 == 2：相等通过 |
| `match/canonical_reversed` | 相同的单个 D 标记 | 反转输入不改变任何结果（逐图形规则） |
| `match/p1_equal_limit` | 1 个标记 `[F]`，值 **2**，限制 3 | E thin 3 == 3 通过（严格 `<`）；F thin 2 < 3 被标记 |
| `match/p2_area_pitfall` | 1 个标记 `[G]`，值 **1** | G 是 1×100：面积 100 会通过，thin 1 违规 |
| `match/p3_per_layer` | 1 个标记 `[Q]`，值 2，限制 3 | P（VIA，thin 2 == VIA 的 2）通过；Q（M1）按 M1 的 3 判定，绝不按 VIA 的 |
| `match/p4_no_rule` | `[]` | R 在 M3 上（无规则）：被跳过，尽管 thin 1 会违反对任何限制 |
| `match/p5_input_order` | 2 个标记 `[Z]` v1，然后 `[Y]` v2 | 列表顺序 = 输入图形顺序 |
| `match/p5_reversed` | 2 个标记 `[Y]` v2，然后 `[Z]` v1 | 反转输入反转列表 |
| `match/p6_wide_flat` | 1 个标记 `[W]`，值 2 | w 10、h 2 → thin 2（捕获仅 w 的实现） |
| `match/p7_tall_thin` | 1 个标记 `[T]`，值 2 | w 2、h 10 → thin 2（捕获仅 h 的实现） |

函数表（`func/*`）：width A 8 · B 4 · D 1 · C 10 · V 2 · G 1 · W 10 · T 2；height A 4 · B 3 · D 6 · C 4 · V 2 · G 100 · W 2 · T 10；thin = 每个图形中两者的最小值（G：min(1, 100) = 1——面积 100 是错误的度量）。

额外的示例文件（每个恰好翻转一个要点；都在 `examples/` 中）：

| 文件 | 要点 | 检查器结果 |
|---|---|---|
| `ex_equal_limit.json` | thin == limit 通过 | 1 个标记 `[F]`，值 2，限制 3（E thin 3 == 3 通过） |
| `ex_area_pitfall.json` | 面积是错误的度量 | 1 个标记 `[G]`，值 1（1×100，面积 100） |
| `ex_per_layer.json` | 仅其自身图层的限制 | 1 个标记 `[Q]`，值 4，限制 **5**（P 在 M1 上通过 4 ≥ 3，尽管它会在 M2 的 5 下失败） |
| `ex_no_rule.json` | 无规则图层被跳过 | 1 个标记 `[S]`，值 1（R 在 M3 上被跳过） |
| `ex_input_order.json` | 输入图形顺序 | 2 个标记 `[Z]` v1、`[Y]` v2 |
| `ex_limit_flip.json` | 限制翻转判定 | min_width M1 = 5 → 3 个标记 `[A]` v4、`[B]` v3、`[D]` v1（输入顺序） |

min_width 的权衡取舍（滑块的思想），标准图形，来自 `sweep/limit_sweep`（M2 保持 3，VIA 保持 2）：

| min_width.M1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 标记 | 0 | 1 | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 3 |

（M1 的 thin 分别为 A 4、B 3、D 1：图形恰好在 thin < 限制时违规。C 和 V 在此范围内从不被标记。）

## 试一试

```bash
# full self-check with every table in detail
python3 examples/width_check.py --show

# check your own implementation (SKIP = function not written yet)
python3 examples/width_check.py --impl my_impl.py

# 0-DELTA parity with the browser lab's JavaScript core (node required)
python3 examples/width_check.py --vs-node

# the lesson-animator pattern-scene data file (Stage 5b --data input)
python3 examples/width_check.py --json > /tmp/pattern-data.json
python3 examples/width_check.py --json --data examples/ex_limit_flip.json

# proof the tables bite: each wrong/ file must FAIL (exit code 1)
python3 examples/width_check.py --impl examples/wrong/wrong_area_metric.py
python3 examples/width_check.py --impl examples/wrong/wrong_constant_answer.py
```

`examples/wrong/` 画廊——每个文件恰好破坏一条规则，检查器会捕获它（FAIL 计数通过在每个文件上运行 `--impl` 实测）：

| 错误文件 | 缺陷 | 被以下捕获（实测） |
|---|---|---|
| `wrong_area_metric.py` | thin = 面积（w×h） | 16 个匹配表 + 8 `func/thin_*` + `limit_sweep` + quiz q1、q2、q4–q7（31 FAIL） |
| `wrong_equal_fails.py` | 产生 `thin <= limit` 标记 | `canonical_all/m1/via/reversed`、`p1_equal_limit`、`p3_per_layer`、`ex_equal_limit`、`limit_sweep`、quiz q1、q2（10 FAIL） |
| `wrong_cross_layer_limit.py` | 每个图形都按 M1 的限制判定 | `canonical_all/via/reversed`、`p3_per_layer`、`p4_no_rule`、`ex_per_layer`、`ex_no_rule`、`limit_sweep`、quiz q1、q2、q7、q8（12 FAIL） |
| `wrong_no_rule_flags.py` | 无规则图层被视为限制 999 | `p4_no_rule`、`ex_no_rule`、quiz q8（3 FAIL） |
| `wrong_input_order.py` | 标记按图形 id 排序 | `p5_input_order`、`ex_input_order`（2 FAIL） |
| `wrong_constant_answer.py` | 死记基准答案，忽略输入 | 所有非标准表：8 个探针 + 6 个示例 + `canonical_m2/via` + `limit_sweep` + quiz q7、q8（19 FAIL）；按构造通过 `canonical_all`——这就是陷阱 |
| `wrong_uses_width_only.py` | thin 仅为 w | `p6_wide_flat`、`ex_limit_flip`、`func/thin_A/B/C/W`、`limit_sweep`、quiz q5（8 FAIL）；由于 D 的 w == thin == 1，它通过标准表——这就是陷阱 |
| `wrong_mutates_input.py` | 排序/改写调用者的图形 | 7 个匹配表（`canonical_*`、`p5_input_order`、`ex_input_order`）上的输入完整性检查——改变状态的检查不是检查 |

## 初始状态提示（追问 *为什么*）

- 用一句话解释为什么 D（1×6）产生标记而 B（4×3）不产生。
- 为什么 `ex_area_pitfall.json` 会标记一个面积为 100 的图形？
- 为什么 B 在恰好 thin 3 对限制 3 时通过——如果比较是 `<=` 会发生什么变化？
- 在 `ex_per_layer.json` 上，为什么 P（thin 4）在 M1 上安全而 Q（thin 4）在 M2 上被标记？
- 没有 `min_width` 规则的图层上的图形会怎样——为什么跳过它比猜测一个限制更安全？
- 在 `ex_limit_flip.json` 上，min_width 为 3、4、5 时分别哪些图形违规？为什么？

## 下一个实验

逐个检查每个图形是手工工作——Lab 05 用按 x 排序的 enter/leave 扫描线事件将此系统化。
