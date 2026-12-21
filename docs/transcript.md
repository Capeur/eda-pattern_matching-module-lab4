# Single-layer region (width)

**Module id:** module01-05-single-layer-region
**Lab:** single-layer-region
**Tracks:** A (implement) · B (browser lab)

## Slide 1 — One shape alone

Lab 03 compared pairs of shapes for space. This lab looks at one shape alone. How thin is too thin? A single region can break a rule all by itself. One bad shape can fail a whole chip. By the end, you will measure thinness and read width markers yourself.

## Slide 2 — The same chip

This is the same chip as in Lab 02 and Lab 03. Five rectangles sit on three layers. A, B and D sit on M1. C sits on M2, and V is a via. Each layer keeps its own colour, so the layers are easy to tell apart. No pairs are formed in this lab.

## Slide 3 — The width rule

Every layer can have a minimum width rule. It is called min width. On M1, the minimum width is three. On M2, it is also three. On the via layer, it is two. A shape that is too thin breaks the rule.

## Slide 4 — Width and height

Each rectangle has a width and a height. The width is its horizontal extent. The height is its vertical extent. A square has equal width and height. A width rule must look at both numbers. One shape is measured at a time.

## Slide 5 — Pause and guess

Look at D on M1. D is one wide and six tall. The limit on M1 is three. Pause and guess: is D too thin for M1?

## Slide 6 — Yes: D is too thin

Yes. D is too thin. Its width is one, and one is under three. The eye can miss a thin shape on a busy chip. But judging one shape by eye is not a method. We need one rule that measures every shape the same way.

## Slide 7 — Measuring one shape

Take one shape at a time. Subtract its left side from its right side. That difference is the width. Subtract its bottom side from its top side. That difference is the height. For D, the width is one and the height is six.

## Slide 8 — The thin of a shape

Now take the smaller of the two numbers. That smaller number is called the thin of the shape. The thin of D is one. It is the width here, because one is smaller than six. A long ribbon is thin, however long it is. The thin is a property of the shape alone.

## Slide 9 — Not the area

Do not use the area. Area multiplies width by height. A shape one wide and one hundred tall has area one hundred. Yet its thin is only one. Area grows quickly when a shape gets longer. A big area can hide a very thin shape.

## Slide 10 — Pause and guess

Here is a shape that is four wide and four tall. Its area is sixteen. Pause and guess: what is its thin?

## Slide 11 — Four

Four. The width is four and the height is four. The smaller of the two is four. So the thin is four. The area of sixteen was a distraction.

## Slide 12 — The comparison

Here is the comparison that decides everything. A shape breaks the rule only when its thin is smaller than the limit. If the thin is larger, the shape passes. Only one comparison is made per shape. The limit comes from the layer of the shape.

## Slide 13 — Strictly smaller

The comparison is strict. Only a smaller thin breaks the rule. A thin exactly equal to the limit passes. Equality is not a violation. Keep this strictness in mind for what follows.

## Slide 14 — B passes by equality

Look at B on M1. B is four wide and three tall. The thin of B is three. The limit on M1 is three. B sits exactly at the limit. Three equals three, so B passes.

## Slide 15 — V passes by equality

The via V is two wide and two tall. The thin of V is two. The limit on the via layer is two. Two equals two, so V passes as well.

## Slide 16 — Pause and guess

Look at A on M1. A is eight wide and four tall. Pause and guess: does A break the width rule?

## Slide 17 — No: A passes

No. The thin of A is four, and four is over three. So A passes. No marker appears for A. Now the limit itself deserves a closer look. Each shape is judged by its own layer's limit.

## Slide 18 — Your own layer's limit

C sits on M2. The thin of C is four. The limit on M2 is three. Four is over three, so C passes. A limit from M2 is never applied to a shape on M1.

## Slide 19 — Same shape, two verdicts

Two identical shapes can get different verdicts. Same width, same height, same area. A shape four by four passes on M1, where the limit is three. The very same shape fails on M2 when the M2 limit is five. Only the shape's own layer decides.

## Slide 20 — No rule, no marker

Some layers have no width rule at all. A shape on such a layer is skipped. It gets no measurement and no marker. No rule means no check. On our chip, every layer has a rule.

## Slide 21 — The marker

When a shape breaks the rule, the matcher records a marker. The marker has the same shape as the space markers of Lab 03. It names the type, which is width. It names the layer and the single shape. It records the thin and the limit. One breaking shape gives one marker.

## Slide 22 — One marker on this chip

Shapes are checked in the order they are listed. On our chip, exactly one shape breaks the rule. So exactly one marker appears. It names D, with thin one and limit three. No other shape gets a marker. That single marker is the result our checker expects.

## Slide 23 — Pause and guess

Now raise the limit on M1 to five. Think about each M1 shape. Pause and guess: how many markers does M1 get?

## Slide 24 — Three markers

Three. All three shapes on M1 break at five. A breaks too, because four is under five. B breaks as well, because three is under five. D still breaks, because one is under five. That makes three markers in total.

## Slide 25 — Lower it again

Lower the limit back to three, and only D breaks. At a limit of one, even D passes. The limit decides how strict the check is. Raise it, and more shapes break. Lower it, and some shapes pass again.

## Slide 26 — Your turn: the browser lab

Your turn in the browser lab. Click a shape and read its width and height. The measurement appears as soon as you click. The verdict badge tells you pass or violation. Try D first, then B. Then try C on M2.

## Slide 27 — Your turn: the slider and the table

Drag the min width slider and watch the verdicts flip. The trace table lists every shape in input order. Each row shows the width, the height, the thin, the limit, and the verdict. Watch a row flip as the limit moves.

## Slide 28 — Your turn: the Python track

On the Python track, call the match width function. Check that exactly one marker comes back. It should name D, with thin one and limit three. The checker recomputes every answer from the shapes. The same rules apply in both tracks.

## Slide 29 — Remember

Remember. The thin is the smaller of width and height, not the area. A marker appears only when the thin is under the limit. Equality passes. Each shape uses its own layer's limit. A layer without a rule is skipped.

## Slide 30 — What comes next

Checking every shape one at a time is manual work. Lab 05 systematizes it with scanline events, sorted by position. The method changes, not the rules. Next: the scanline sweep.
