"""77972 Lecture 02 — Cell kinetics and information (2026-10-20).

Visuals adapted from the course Lecture 02 storyboard. The JSON files beside
this module provide the storyboard and measured 30 fps narration boundaries.
Mux media/lec02_narration.wav after rendering Lecture02.
"""
import json
import math
import random
from pathlib import Path

from manim import (
    Axes, Arrow, Circle, Create, DashedLine, DOWN, Dot, FadeIn, FadeOut,
    GrowFromEdge, Indicate, LaggedStart, LaggedStartMap, LEFT, Line, MathTex,
    Rectangle, RIGHT, RoundedRectangle, Scene, Text, UP, VGroup, VMobject,
    Write, config,
)

HERE = Path(__file__).resolve().parent
BG = "#1c1c1c"
INK, MUTED = "#f2f4f8", "#b9c1cd"
GOLD, CYAN, CORAL, GREEN, PURPLE = "#fbbf24", "#67d9f2", "#ff8585", "#78e0aa", "#c1a8ff"
COLORS = (CYAN, GOLD, CORAL, GREEN, PURPLE)



def label(value, size=28, color=INK, width=12.7):
    item = Text(str(value), font="Inter", font_size=size, color=color)
    if item.width > width:
        item.scale_to_fit_width(width)
    return item


def math_label(expression, size=43, width=12.4):
    item = MathTex(expression, font_size=size, color=INK)
    if item.width > width:
        item.scale_to_fit_width(width)
    return item


def at(item, x, y):
    return item.move_to([x, y, 0])


def card(title, x, y, width=3.1, color=CYAN):
    box = RoundedRectangle(width=width, height=0.85, corner_radius=0.13, color=color,
                           fill_color=color, fill_opacity=0.12, stroke_width=2)
    return at(VGroup(box, label(title, 26, width=width - 0.25)), x, y)


def positions(n, extent):
    if n == 1:
        return [0]
    return [-extent / 2 + extent * i / (n - 1) for i in range(n)]


def legend(names, y=-1.6):
    items = VGroup(*[
        VGroup(Dot(radius=0.075, color=COLORS[i]), label(name, 24))
        .arrange(RIGHT, buff=0.12) for i, name in enumerate(names)
    ]).arrange(RIGHT, buff=0.43)
    return at(items, 0, y)


def flow(nodes, edges=()):
    cards = VGroup(*[card(title, x, 0.6) for title, x in zip(nodes, positions(len(nodes), 8.8))])
    links = VGroup()
    for i, (left, right) in enumerate(zip(cards, cards[1:])):
        arrow = Arrow(left.get_right(), right.get_left(), buff=0.08, stroke_width=4, color=GOLD)
        link = VGroup(arrow)
        if i < len(edges):
            link.add(label(edges[i], 24, GOLD).next_to(arrow, UP, buff=0.19))
        links.add(link)
    return cards, links


def curves(x, y, xlabel, ylabel, series, markers=(), dots=False):
    def ticks(bounds):
        a, b = bounds
        gap = (b - a) / 4
        return [a + gap * i for i in range(5)]

    axes = Axes(x_range=[*x, (x[1] - x[0]) / 4], y_range=[*y, (y[1] - y[0]) / 4],
                x_length=8.0, y_length=2.8, tips=False,
                axis_config={"include_ticks": True, "color": MUTED, "stroke_width": 2})
    at(axes, 0, 0.52)
    captions = VGroup(
        label(ylabel, 22, MUTED).next_to(axes, UP, buff=0.14).align_to(axes, LEFT),
    )
    if xlabel:
        captions.add(label(xlabel, 22, MUTED).next_to(axes, RIGHT, buff=0.22)
                     .align_to(axes.x_axis, DOWN))
    for tick in ticks(x):
        captions.add(label(f"{tick:g}", 17, MUTED).next_to(axes.c2p(tick, 0), DOWN, buff=0.13))
    for tick in ticks(y)[1:]:
        captions.add(label(f"{tick:g}", 17, MUTED).next_to(axes.c2p(x[0], tick), LEFT, buff=0.13))
    traces = VGroup()
    for i, (_, points) in enumerate(series):
        xy = [axes.c2p(*pair) for pair in points]
        path = VMobject(color=COLORS[i], stroke_width=5)
        path.set_points_as_corners(xy)
        if dots:
            traces.add(VGroup(*[Dot(point, color=COLORS[i], radius=0.10) for point in xy]))
        else:
            traces.add(path)
    callouts = VGroup()
    for px, py, name in markers:
        location = axes.c2p(px, py)
        callouts.add(DashedLine(axes.c2p(px, 0), location, color=GOLD, stroke_width=2),
                     Dot(location, color=GOLD, radius=0.09),
                     label(name, 22, GOLD).next_to(location, UP + RIGHT, buff=0.09))
    return VGroup(axes, captions), traces, legend([name for name, _ in series], y=-1.46), callouts


def bars(labels, series, ylabel, ymax):
    x0, x1, y0, height = -4.5, 4.5, -0.86, 2.8
    axis = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=MUTED),
                  Line([x0, y0, 0], [x0, y0 + height, 0], color=MUTED),
                  at(label(ylabel, 23, MUTED), x0 + 0.2, y0 + height + 0.26))
    for i in range(1, 5):
        tick_y = y0 + height * i / 4
        axis.add(Line([x0, tick_y, 0], [x1, tick_y, 0], color=MUTED,
                      stroke_opacity=0.19, stroke_width=1))
        axis.add(label(f"{ymax * i / 4:.2g}", 18, MUTED)
                 .next_to([x0, tick_y, 0], LEFT, buff=0.12))
    stacks = [VGroup() for _ in series]
    stride = (x1 - x0) / len(labels)
    bar_width = stride * 0.72 / len(series)
    for i, name in enumerate(labels):
        center = x0 + (i + 0.5) * stride
        axis.add(at(label(name, 22, width=stride - 0.09), center, y0 - 0.23))
        for j, (_, values) in enumerate(series):
            value = values[i]
            if value > 0:
                bar_height = height * value / ymax
                x = center + (j - (len(series) - 1) / 2) * bar_width
                block = Rectangle(width=bar_width * 0.9, height=bar_height, color=COLORS[j],
                                  stroke_width=0, fill_color=COLORS[j], fill_opacity=0.9)
                stacks[j].add(at(block, x, y0 + bar_height / 2))
    return axis, stacks, legend([name for name, _ in series])


def grid(rows, highlight=()):
    highlights = {tuple(pair) for pair in highlight}
    row_width = min(10.6, len(rows[0]) * 3.15)
    spacing = row_width / len(rows[0])
    all_rows = VGroup()
    for r, row in enumerate(rows):
        cards = VGroup()
        for c, value in enumerate(row):
            focus = (r, c) in highlights
            shade = GOLD if focus else CYAN if r == 0 or c == 0 else MUTED
            cell = Rectangle(width=spacing - 0.055, height=0.51, color=shade,
                             fill_color=shade, fill_opacity=0.15 if focus else 0.06,
                             stroke_opacity=0.75 if focus else 0.28, stroke_width=1.5)
            text = label(value, 26, shade if focus or r == 0 else INK, width=spacing - 0.23)
            cards.add(at(VGroup(cell, text), spacing * (c - (len(row) - 1) / 2), 0))
        all_rows.add(cards)
    return at(all_rows.arrange(DOWN, buff=0.065), 0, 0.55)


def steps(lines):
    items = VGroup()
    for i, (tag, formula) in enumerate(lines):
        y = 1.49 - i * 0.95
        items.add(VGroup(at(label(tag, 24, CYAN, width=3.1), -4.2, y),
                         at(math_label(formula, 38, 8.5), 1.38, y)))
    return items



class StrictSyncScene(Scene):
    """Schedule storyboard beats on absolute narration frame boundaries."""

    def construct(self):
        self.camera.background_color = BG
        fps = config.frame_rate
        assert fps == 30, "The narration timeline requires --fps 30"
        story = json.loads((HERE / "lec02_story.json").read_text())
        timing = json.loads((HERE / "lec02_timing.json").read_text())
        self.add(at(label("77972  /  Lecture 02  /  Cell kinetics and information", 20, CYAN), 0, 3.62))
        cursor = 0
        for chapter in story:
            self.next_section(chapter["title"])
            for beat in chapter["beats"]:
                key = beat["key"]
                start, end = (timing[key][field] for field in ("start", "end"))
                assert start == cursor < end
                self.run_beat(beat, start, end, final=key == "02limits")
                cursor = end
        self.wait(2)

    def until(self, frame):
        current = round(self.renderer.time * 30)
        assert current <= frame, (current, frame)
        if frame > current:
            self.wait((frame - current + 1e-6) / 30)
        assert round(self.renderer.time * 30) == frame

    def run_beat(self, beat, start, end, final):
        self.until(start)
        span = end - start
        title = at(label(beat["title"], 42), 0, 2.95)
        before = set(self.mobjects)
        self.play(FadeIn(title), run_time=12 / 30)
        stages = getattr(self, "show_" + beat["kind"])(**beat["params"])
        for i, stage in enumerate(stages):
            fraction = (0.045, 0.24, 0.41, 0.62)[i]
            self.until(start + round(span * fraction))
            self.play(stage, run_time=24 / 30)
        if beat["eq"]:
            formula = math_label(beat["eq"])
            if formula.height > 0.95:
                formula.scale_to_fit_height(0.95)
            self.until(start + round(span * 0.72))
            self.play(Write(at(formula, 0, -2.34)), run_time=30 / 30)
        if beat["takeaway"]:
            self.until(start + round(span * 0.82))
            self.play(FadeIn(at(label(beat["takeaway"], 25, GOLD), 0, -3.16)), run_time=12 / 30)
        if not final:
            self.until(end - 9)
            self.play(*(FadeOut(obj) for obj in self.mobjects if obj not in before), run_time=9 / 30)
        self.until(end)
        print(f"SYNC {beat['key']} {start} {end}", flush=True)



    def show_jensen(self, lines):
        axes = Axes(x_range=[0.4, 1.6, 0.4], y_range=[-0.7, 1.35, 0.5],
                    x_length=3.1, y_length=2.75, tips=False,
                    axis_config={"color": MUTED, "include_ticks": False})
        at(axes, -4.7, 0.15)
        left, right = 0.5, 1.5
        phi = lambda u: -math.log2(u)
        graph = axes.plot(phi, x_range=[left, right], color=CYAN)
        chord = Line(axes.c2p(left, phi(left)), axes.c2p(right, phi(right)), color=GOLD)
        mean = (phi(left) + phi(right)) / 2
        gap = DashedLine(axes.c2p(1, 0), axes.c2p(1, mean), color=GOLD)
        legend = label("Average height lies above the curve", 20, GOLD, 3.45)
        legend.next_to(axes, DOWN, buff=0.23)
        equations = VGroup(*[
            VGroup(label(tag, 22, CYAN), math_label(formula, 33, 8.3))
            .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            for tag, formula in lines
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.40)
        at(equations, 1.91, 0.10)
        return [
            LaggedStart(FadeIn(axes), Create(graph), Create(chord), Create(gap),
                        FadeIn(legend), lag_ratio=0.18),
            FadeIn(equations[0]),
            FadeIn(equations[1]),
            LaggedStartMap(FadeIn, equations[2:], lag_ratio=0.35),
        ]


    def show_flow(self, nodes, edges):
        cards, links = flow(nodes, edges)
        return [LaggedStartMap(FadeIn, cards, lag_ratio=0.21), LaggedStartMap(FadeIn, links)]


    def show_curves(self, **params):
        axis, traces, key, calls = curves(**params)
        stages = [FadeIn(VGroup(axis, key)), LaggedStartMap(Create, traces, lag_ratio=0.30)]
        if calls:
            stages.append(LaggedStartMap(FadeIn, calls))
        return stages


    def show_bars(self, **params):
        axis, stacks, key = bars(**params)
        return [FadeIn(VGroup(axis, key)),
                LaggedStart(*[LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in group], lag_ratio=0.08)
                              for group in stacks if group], lag_ratio=0.32)]


    def show_grid(self, **params):
        table = grid(**params)
        focus = VGroup(*[table[r][c][0].copy() for r, c in params.get("highlight", [])])
        staged = [LaggedStartMap(FadeIn, table, lag_ratio=0.22)]
        if focus:
            staged.append(Indicate(focus, color=GOLD))
        return staged


    def show_steps(self, lines):
        return [FadeIn(row, shift=RIGHT * 0.12) for row in steps(lines)]


    def show_turnover(self, count, change):
        assert (count, change) == (100, 20)
        panel = VGroup(RoundedRectangle(width=6, height=2.5, corner_radius=0.18, color=MUTED),
                       at(label("100 cells", 27), 0, 1.91))
        resident = VGroup(*[
            Dot([(i % 20 - 9.5) * 0.272, (2 - i // 20) * 0.32, 0], radius=0.073, color=CYAN)
            for i in range(count)
        ])
        outgoing = VGroup(*resident[-change:])
        incoming = outgoing.copy().set_color(GOLD)
        in_text = at(label("20 enter", 25, GOLD), -4.73, 0.42)
        out_text = at(label("20 leave", 25, CYAN), 4.73, 0.42)
        arrows = VGroup(in_text, out_text,
                        Arrow([-5.7, 0, 0], [-3.1, 0, 0], color=GOLD, buff=0.1),
                        Arrow([3.1, 0, 0], [5.7, 0, 0], color=CYAN, buff=0.1))
        return [FadeIn(VGroup(panel, resident)), FadeIn(arrows),
                LaggedStart(FadeOut(outgoing, shift=RIGHT * 3.8),
                            FadeIn(incoming, shift=LEFT * 4), lag_ratio=0.07)]


    def show_survival(self):
        arrivals = VGroup()
        at_time = VGroup()
        for i, x in enumerate(positions(7, 8.1)):
            y = 0.17
            opacity = math.exp(-0.34 * (6 - i))
            arrivals.add(at(Rectangle(width=0.51, height=1.0, color=CYAN, fill_opacity=0.2), x, y))
            at_time.add(at(Rectangle(width=0.51, height=opacity, stroke_width=0,
                                     fill_color=GOLD, fill_opacity=1), x, y - 0.5 + opacity / 2))
        labels = VGroup(at(label("Earlier arrival", 24, MUTED), -3.9, -0.95),
                        at(label("Observation time", 24, GOLD), 3.9, -0.95),
                        at(label("The same starting contribution loses more when it arrives earlier", 25), 0, 1.32))
        derivative = at(math_label(r"\frac{d}{dt}\!\left(e^{dt}D\right)=ke^{dt}S(t)", 36), 0, -1.57)
        return [FadeIn(labels), LaggedStartMap(FadeIn, arrivals, lag_ratio=0.15),
                LaggedStartMap(GrowFromEdge, at_time, arg_creator=lambda obj: (obj, DOWN), lag_ratio=0.13),
                FadeIn(derivative)]


    def show_split(self, left, middle, top, bottom, incoming, top_edge, bottom_edge):
        first, second = card(left, -4.3, 0.50), card(middle, 0, 0.50)
        upper, lower = card(top, 4.52, 1.4, color=GOLD), card(bottom, 4.52, -0.5, color=CORAL)
        transfer = VGroup(Arrow(first.get_right(), second.get_left(), color=CYAN, buff=0.06),
                          at(label(incoming, 22, CYAN), -2.15, 1.26))
        branch = VGroup(Arrow(second.get_right(), upper.get_left(), color=GOLD, buff=0.10),
                        Arrow(second.get_right(), lower.get_left(), color=CORAL, buff=0.10),
                        at(label(top_edge, 21, GOLD), 2.14, 1.62),
                        at(label(bottom_edge, 21, CORAL), 2.11, -0.86))
        return [FadeIn(VGroup(first, second)), FadeIn(transfer),
                LaggedStart(FadeIn(VGroup(upper, lower)), FadeIn(branch), lag_ratio=0.25)]


    def show_waiting(self):
        dyadic = VGroup()
        for i, x in enumerate(positions(8, 6.6)):
            dyadic.add(VGroup(at(Rectangle(width=0.87, height=0.53, color=CYAN, fill_opacity=0.13), x, 1.83),
                              at(label(format(i, "03b"), 21), x, 1.83)))
        axis, stacks, _ = bars([str(i) for i in range(1, 6)],
                                [("First success", [0.25 * 0.75**i for i in range(5)])], "Probability", 0.32)
        probability = VGroup(axis, *stacks)
        probability.scale(0.68).move_to([0, -0.30, 0])
        return [LaggedStartMap(FadeIn, dyadic, lag_ratio=0.15), FadeIn(axis),
                LaggedStart(*[GrowFromEdge(bar, DOWN) for bar in stacks[0]], lag_ratio=0.16)]


    def show_marker_space(self):
        rng = random.Random(77972)
        dots = VGroup()
        for i in range(125):
            a = rng.uniform(0.12, 0.94)
            b = 0.12 + 0.78 * a**1.5 + rng.gauss(0, 0.095)
            dots.add(Dot([-5.75 + a * 4.15, -0.72 + b * 2.8, 0],
                         radius=0.024, color=MUTED, fill_opacity=0.65))
        xbase, ybase = -5.75, -0.72
        axes = VGroup(Arrow([xbase, ybase, 0], [-1.33, ybase, 0], buff=0, color=MUTED),
                      Arrow([xbase, ybase, 0], [xbase, 2.03, 0], buff=0, color=MUTED),
                      at(label("CD11b signal (log)", 22, MUTED), -3.65, -1.04),
                      at(label("Ly6G signal (log)", 22, MUTED), -4.71, 2.19),
                      at(label("Cells in marker space", 25), -3.60, -1.53))
        line = VMobject(color=CYAN, stroke_width=2)
        line.set_points_as_corners([[-5.75 + a * 4.15, -0.72 + (0.12 + 0.78 * a**1.5) * 2.8, 0]
                                    for a in [j / 40 for j in range(3, 39)]])
        bins = VGroup()
        for i, a in enumerate((0.26, 0.82)):
            bin_outline = Circle(radius=0.19, color=COLORS[i], stroke_width=3)
            bins.add(at(bin_outline, -5.75 + a * 4.15, -0.72 + (0.12 + 0.78 * a**1.5) * 2.8))
        samples = [i * 2.5 for i in range(61)]
        series = [(name, [(t, 0.98 * (t / peak)**3 * math.exp(3 * (1 - t / peak)))
                          for t in samples]) for name, peak in [("Earlier bin", 45), ("Later bin", 85)]]
        chart, curves_, key, _ = curves([0, 150], [0, 1.1], "Hours", "Mean label per cell", series)
        right = VGroup(chart, curves_, key).scale(0.58).move_to([2.8, 0.43, 0])
        qualifier = at(label("Schematic curves at the lecture’s approximate peaks", 22, MUTED), 2.85, -1.55)
        return [FadeIn(VGroup(axes, dots)), LaggedStart(Create(line), FadeIn(bins)),
                FadeIn(VGroup(right[0], qualifier)),
                LaggedStart(LaggedStartMap(Create, right[1]), FadeIn(right[2]), lag_ratio=0.23)]


    def show_areas(self):
        domain = [i / 16 for i in range(97)]
        series = [("Source", [(t, math.exp(-t)) for t in domain]),
                  ("Destination", [(t, t * math.exp(-t)) for t in domain])]
        charts = VGroup()
        fills = VGroup()
        paths = VGroup()
        for i, (name, data) in enumerate(series):
            axis = Axes(x_range=[0, 6, 2], y_range=[0, 1.05, 0.5], x_length=4.25, y_length=2.35,
                        tips=False, axis_config={"color": MUTED, "stroke_width": 1.5})
            at(axis, (-3.1, 3.1)[i], 0.59)
            coords = [axis.c2p(t, value) for t, value in data]
            curve_ = VMobject(stroke_color=COLORS[i], stroke_width=4).set_points_as_corners(coords)
            area = VMobject(fill_color=COLORS[i], fill_opacity=0.46, stroke_width=0)
            area.set_points_as_corners([axis.c2p(0, 0), *coords, axis.c2p(6, 0), axis.c2p(0, 0)])
            charts.add(VGroup(axis, label(name, 26, COLORS[i]).next_to(axis, UP, buff=0.13),
                              label("Time (hours)", 22, MUTED).next_to(axis, DOWN, buff=0.14)))
            fills.add(area)
            paths.add(curve_)
        return [FadeIn(charts), LaggedStartMap(Create, paths, lag_ratio=0.3),
                LaggedStartMap(FadeIn, fills, lag_ratio=0.3)]



class Lecture02(StrictSyncScene):
    """The full seven-section lecture."""


class Lecture02Keyframe(Scene):
    """The worked pulse-response example, in its fully revealed state."""

    def construct(self):
        self.camera.background_color = BG
        story = json.loads((HERE / "lec02_story.json").read_text())
        beat = next(beat for chapter in story for beat in chapter["beats"]
                    if beat["key"] == "02e")
        self.add(at(label("77972  /  Lecture 02  /  Cell kinetics and information", 20, CYAN), 0, 3.62),
                 at(label(beat["title"], 42), 0, 2.95),
                 *curves(**beat["params"]),
                 at(math_label(beat["eq"]), 0, -2.34),
                 at(label(beat["takeaway"], 25, GOLD), 0, -3.16))
        self.wait(2)
