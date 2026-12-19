"""77972 - Physical Models of Biological Systems
Lecture 7 - Stochastic kinetics and master equations (1 December 2026)

A narrated, full-lecture explainer in seven scenes.  The timing table below is
generated from the measured durations of the narration track, so every page of
animation is paced to the sentence that describes it.  Render with

    manim -qh --fps 30 --media_dir media Lec07_Stochastic_Kinetics_and_Master_Equations.py StochasticKinetics

Source notation follows Lecture_Summaries/Lec07_Stochastic_Kinetics_and_Master_Equations.tex
"""

import json
from pathlib import Path

from math import comb, exp, factorial, sqrt

import numpy as np
from manim import *

BG = "#1c1c1c"
INK = "#f3f4f6"
MUTED = "#aeb7c5"
BLUE = "#3b82f6"
GOLD = "#fbbf24"
GREEN = "#22c55e"
RED = "#ef4444"
TEAL = "#2dd4bf"
VIOLET = "#a78bfa"

AX = {"color": MUTED, "stroke_width": 2}


# Frame indices at 30 fps, measured from the synthesized narration.
TIMING = {
    '01a': {'start': 0, 'end': 633},
    '01b': {'start': 633, 'end': 1342},
    '01c': {'start': 1342, 'end': 2879},
    '01d': {'start': 2879, 'end': 3947},
    '01e': {'start': 3947, 'end': 4956},
    '01f': {'start': 4956, 'end': 6026},
    '02a': {'start': 6026, 'end': 7384},
    '02b': {'start': 7384, 'end': 8218},
    '02c': {'start': 8218, 'end': 9219},
    '02d': {'start': 9219, 'end': 10088},
    '03a': {'start': 10088, 'end': 11304},
    '03b': {'start': 11304, 'end': 12479},
    '03c': {'start': 12479, 'end': 13585},
    '03d': {'start': 13585, 'end': 14830},
    '03e': {'start': 14830, 'end': 16905},
    '04a': {'start': 16905, 'end': 17880},
    '04b': {'start': 17880, 'end': 19355},
    '04c': {'start': 19355, 'end': 21023},
    '05a': {'start': 21023, 'end': 21808},
    '05b': {'start': 21808, 'end': 22618},
    '05c': {'start': 22618, 'end': 23686},
    '06a': {'start': 23686, 'end': 25111},
    '06b': {'start': 25111, 'end': 26184},
    '06c': {'start': 26184, 'end': 27452},
    '07a': {'start': 27452, 'end': 29364},
    '07b': {'start': 29364, 'end': 30210},
    '07c': {'start': 30210, 'end': 31852},
    '07d': {'start': 31852, 'end': 34195},
}

# Holds between visual reveals, in frames.
PAD = {
    '01a': 102,
    '01b': 61,
    '01c': 126,
    '01d': 77,
    '01e': 94,
    '01f': 85,
    '02a': 72,
    '02b': 71,
    '02c': 81,
    '02d': 77,
    '03a': 62,
    '03b': 64,
    '03c': 83,
    '03d': 98,
    '03e': 126,
    '04a': 107,
    '04b': 126,
    '04c': 126,
    '05a': 80,
    '05b': 68,
    '05c': 126,
    '06a': 126,
    '06b': 100,
    '06c': 93,
    '07a': 126,
    '07b': 126,
    '07c': 84,
    '07d': 116,
}

SCENE_TITLES = {
    "01a": "Title",
    "01b": "Two questions, one clock",
    "01c": "Slots, coins and the survival curve",
    "01d": "The exponential density",
    "01e": "Poisson counts",
    "01f": "Mean and spread of a count",
    "02a": "Thinning: retention multiplies the rate",
    "02b": "Superposition: rates add",
    "02c": "Racing clocks",
    "02d": "Two independent draws",
    "03a": "Myosin-V under a fluorescent label",
    "03b": "What the dye geometry measures",
    "03c": "Dwell histograms: resolved vs. hidden steps",
    "03d": "Convolving two waits",
    "03e": "Hidden step or random loss?",
    "04a": "Maximum entropy: the setup",
    "04b": "Support and constraints pick the density",
    "04c": "The exponential family",
    "05a": "The clocked random walk",
    "05b": "The continuous-time random walk",
    "05c": "Same variance, different process",
    "06a": "Choosing the state",
    "06b": "The immigration-death network",
    "06c": "Ensemble mean and relaxation",
    "07a": "Gillespie's direct method",
    "07b": "One simulation update by hand",
    "07c": "The master equation",
    "07d": "Continuum limit and summary",
}


def mt(tex, size=40, color=INK):
    equation = MathTex(tex, font_size=size, color=color)
    if equation.width > 12.8:
        equation.scale_to_fit_width(12.8)
    return equation


def poisson_bars(ax, mu, n_max=12, color=GOLD, width=0.26, min_h=0.02):
    """Bars of the Poisson pmf drawn on an existing Axes."""
    g = VGroup()
    for n in range(n_max + 1):
        p = exp(-mu) * mu**n / factorial(n)
        if p < 1e-4:
            continue
        top = ax.c2p(n, p)
        bot = ax.c2p(n, 0)
        h = max(top[1] - bot[1], min_h)
        bar = Rectangle(
            width=width, height=h, color=color, fill_opacity=0.85, stroke_width=1
        )
        bar.move_to([top[0], bot[1] + h / 2.0, 0])
        g.add(bar)
    return g


def step_graph(ax, corners, color=BLUE, width=3):
    return VMobject(stroke_width=width, color=color).set_points_as_corners(corners)


class StrictSyncScene(Scene):
    """Enforce narration boundaries on the renderer's 30 fps frame clock."""

    pace = 1.0

    def construct(self):
        assert config.frame_rate == 30, "Render with --fps 30 to match narration"
        self.camera.background_color = BG
        self.pad = 0
        timing_path = Path(__file__).parent / "media/lec07_strict_audio/timing.json"
        timing = json.loads(timing_path.read_text())
        assert list(timing) == list(TIMING)
        for sid, segment in timing.items():
            original = TIMING[sid]
            self.pace = (segment["end"] - segment["start"]) / (original["end"] - original["start"])
            assert self.frame == segment["start"], (sid, self.frame, segment)
            self.fade_page()
            self.pad = round(PAD.get(sid, 0) * self.pace)
            getattr(self, "seg_" + sid)()
            self.hold_frames(segment["end"] - self.frame)
            assert self.frame == segment["end"], (sid, self.frame, segment)
            print(f"[SYNC] {sid} {segment['start']} {self.frame}", flush=True)
        self.hold_frames(60)

    @property
    def frame(self):
        return round(self.renderer.time * 30)

    def hold_frames(self, frames):
        assert frames >= 0, f"Narration segment overran by {-frames} frames"
        if frames:
            self.wait(frames / 30 + 1e-7, frozen_frame=True)

    def P(self, *anims, run_time=1.0, **kwargs):
        frames = round(run_time * 30 * self.pace)
        self.play(*anims, run_time=frames / 30 - 1e-7, **kwargs)
        self.hold_frames(self.pad)

    def W(self, seconds):
        self.hold_frames(round(seconds * 30 * self.pace))

    def fade_page(self):
        if self.mobjects:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.4 - 1e-7)
            self.clear()


class StochasticKinetics(StrictSyncScene):
    """Seven scenes in the order of the narration transcript."""

    def show(self, *mobs, run_time=1.0, lag=None):
        group = VGroup(*mobs)
        if lag:
            self.P(LaggedStartMap(FadeIn, group, lag_ratio=lag), run_time=run_time)
        else:
            self.P(FadeIn(group), run_time=run_time)

    def hdr(self, num, text):
        n = Text(num, color=BLUE, font_size=22, weight=BOLD)
        t = Text(text, color=MUTED, font_size=22)
        g = VGroup(n, t).arrange(RIGHT, buff=0.18)
        g.to_corner(UL, buff=0.45)
        return g

    def caption(self, tex, y=-3.35, size=26, color=MUTED):
        c = Text(tex, font_size=size, color=color)
        c.move_to([0, y, 0])
        return c

    # ------------------------------------------------------------- scene 1
    def seg_01a(self):
        kicker = Text(
            "77972   ·   PHYSICAL MODELS OF BIOLOGICAL SYSTEMS", color=MUTED, font_size=20
        )
        title = Text(
            "Stochastic kinetics\nand master equations",
            color=INK,
            font_size=56,
            line_spacing=0.95,
        )
        rule = Line(LEFT * 2.7, RIGHT * 2.7, color=BLUE, stroke_width=3)
        sub = Text("Lecture 7   ·   1 December 2026", color=MUTED, font_size=24)
        VGroup(kicker, title, rule, sub).arrange(DOWN, buff=0.32).move_to(UP * 0.1)
        self.show(kicker, run_time=0.9)
        self.show(title, run_time=1.3)
        self.show(rule, sub, run_time=0.9)
        self.W(4.0)

    def seg_01b(self):
        q1 = Text("WHEN does the next event happen?", font_size=30, color=GOLD)
        q2 = Text("HOW MANY events in a window?", font_size=30, color=TEAL)
        q1.move_to(UP * 1.95)
        q2.move_to(DOWN * 1.95)

        dial = Circle(radius=0.62, color=BLUE, stroke_width=3)
        ticks = VGroup(
            *[
                Line(0.50 * UP, 0.62 * UP, color=BLUE, stroke_width=2).rotate(a)
                for a in [0, PI / 2, PI, 3 * PI / 2]
            ]
        )
        hand = Line(ORIGIN, 0.44 * UP, color=BLUE, stroke_width=3)
        clock = VGroup(dial, ticks, hand)

        up_link = Line(q1.get_bottom(), clock.get_top() + UP * 0.05, color=MUTED, stroke_width=2)
        down_link = Line(
            clock.get_bottom() + DOWN * 0.05, q2.get_top(), color=MUTED, stroke_width=2
        )
        answer = Text("one clock  ·  two laws", font_size=26, color=BLUE).move_to(
            DOWN * 2.95
        )

        self.show(self.hdr("1", "Poisson counts and exponential waits"), run_time=0.7)
        self.show(q1, run_time=1.0)
        self.show(q2, run_time=1.0)
        self.show(clock, up_link, down_link, run_time=1.2)
        self.P(Rotate(hand, angle=-2.2 * PI, about_point=ORIGIN), run_time=2.5)
        self.show(answer, run_time=0.9)
        self.W(1.5)

    def seg_01c(self):
        head = Text("Chop time into M slots of width Δt", font_size=30, color=INK)
        head.move_to(UP * 2.55)
        self.show(self.hdr("1", "Slots, coins and the survival curve"), run_time=0.6)
        self.show(head, run_time=0.8)

        rng = np.random.default_rng(7)
        M, xi = 12, 0.25
        hits = rng.random(M) < xi
        slots = VGroup(
            *[
                Rectangle(width=0.62, height=0.56, color=MUTED, stroke_width=1.5)
                for _ in range(M)
            ]
        ).arrange(RIGHT, buff=0.1)
        slots.move_to(UP * 1.0)
        self.show(slots, run_time=1.2, lag=0.06)

        filled = VGroup()
        for rect, hit in zip(slots, hits):
            if hit:
                filled.add(
                    Rectangle(
                        width=0.62,
                        height=0.56,
                        color=GOLD,
                        fill_opacity=0.85,
                        stroke_width=0,
                    ).move_to(rect)
                )
        self.show(filled, run_time=1.6, lag=0.12)

        cap = Text(
            "each slot fires independently with probability ξ = β Δt",
            font_size=24,
            color=MUTED,
        ).move_to(UP * 0.05)
        self.show(cap, run_time=0.8)

        surv = mt(
            r"(1-\xi)^{M}=\left(1-\beta\,\Delta t\right)^{t/\Delta t}"
            r"\;\longrightarrow\;e^{-\beta t}",
            size=42,
        ).move_to(DOWN * 1.45)
        self.show(surv, run_time=1.4)

        tail = Text(
            "survival: the probability that we are still waiting at time t",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 2.55)
        self.show(tail, run_time=0.9)
        self.W(2.0)

    def seg_01d(self):
        self.show(self.hdr("1", "The exponential density"), run_time=0.6)
        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 1.05, 0.25],
            x_length=7.6,
            y_length=3.2,
            axis_config=AX,
            tips=False,
        ).move_to(DOWN * 0.55)
        self.show(ax, run_time=1.0)

        curve = ax.plot(lambda x: np.exp(-x), color=BLUE, stroke_width=4)
        self.P(Create(curve), run_time=1.8)

        xlab = Text("β t", font_size=26, color=MUTED).next_to(ax.x_axis.get_right(), RIGHT, buff=0.15)
        ylab = mt(r"f_T(t)/\beta", size=27, color=MUTED).next_to(
            ax.y_axis.get_top(), UP, buff=0.12
        )
        self.show(xlab, ylab, run_time=0.6)

        area = ax.get_area(curve, x_range=[1, 5], color=GOLD, opacity=0.3)
        self.P(FadeIn(area), run_time=1.0)
        tick = DashedLine(ax.c2p(1, 0), ax.c2p(1, np.exp(-1)), color=GOLD, stroke_width=2)
        self.P(Create(tick), run_time=0.6)
        lab = mt(r"\Pr(T>1/\beta)=e^{-1}", size=28, color=GOLD).move_to([1.15, 0.3, 0])
        self.show(lab, run_time=0.7)

        dens = mt(r"f_T(t)=\beta e^{-\beta t},\qquad t\ge 0", size=44).move_to(
            DOWN * 2.95
        )
        self.show(dens, run_time=1.1)
        memoryless = mt(
            r"\Pr(T>s+t\mid T>s)=\frac{e^{-\beta(s+t)}}{e^{-\beta s}}=e^{-\beta t}",
            size=34, color=GOLD,
        ).move_to(UP * 2.45)
        self.show(memoryless, run_time=0.9)
        self.W(1.2)

    def seg_01e(self):
        self.show(self.hdr("1", "Poisson counts"), run_time=0.6)
        ax = Axes(
            x_range=[-0.6, 11, 1],
            y_range=[0, 0.26, 0.05],
            x_length=8.2,
            y_length=3.0,
            axis_config=AX,
            tips=False,
        ).move_to(UP * 0.45)

        self.show(ax, run_time=0.9)
        mu = 3.0
        bars = poisson_bars(ax, mu, n_max=11)
        self.P(LaggedStartMap(GrowFromEdge, bars, edge=DOWN, lag_ratio=0.1), run_time=2.0)

        xlab = Text("n", font_size=26, color=MUTED).next_to(ax.x_axis.get_right(), RIGHT, buff=0.15)
        ylab = Text("probability", font_size=26, color=MUTED).next_to(
            ax.y_axis.get_top(), UP, buff=0.1
        )
        self.show(xlab, ylab, mt(r"\beta t=3", size=28, color=GOLD).move_to([3.05, 2.18, 0]), run_time=0.6)

        form = mt(
            r"\Pr(N(t)=n)=e^{-\beta t}\,\frac{(\beta t)^n}{n!}", size=42
        ).move_to(DOWN * 2.15)
        discrete = mt(r"\binom{M}{n}(\beta\Delta t)^n(1-\beta\Delta t)^{M-n}"
                      r"\quad\xrightarrow{\Delta t\to0}\quad "
                      r"e^{-\beta t}\frac{(\beta t)^n}{n!}", 36).move_to(form)
        self.show(discrete)
        self.P(FadeOut(discrete), FadeIn(form))


        rows = VGroup(
            mt(r"\mathbb{E}[N]=\beta t", size=34, color=TEAL),
            mt(r"\operatorname{Var}(N)=\beta t", size=34, color=TEAL),
            mt(r"\mathrm{Fano}=1", size=34, color=GOLD),
        ).arrange(RIGHT, buff=0.9)
        rows.move_to(DOWN * 3.0)
        self.show(rows, run_time=1.0)
        self.W(1.0)

    def seg_01f(self):
        self.show(self.hdr("1", "Mean and spread of a count"), run_time=0.6)
        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 10, 2],
            x_length=7.4,
            y_length=3.6,
            axis_config=AX,
            tips=False,
        ).move_to(DOWN * 0.35)
        self.show(ax, run_time=0.9)

        rng = np.random.default_rng(11)
        t, n = 0.0, 0
        corners = [ax.c2p(0, 0)]
        prev = 0
        while True:
            t += rng.exponential(1.0)
            if t > 5.0:
                break
            n += 1
            corners += [ax.c2p(t, prev), ax.c2p(t, n)]
            prev = n
        corners.append(ax.c2p(5.0, prev))
        path = step_graph(ax, corners, color=BLUE, width=3)
        self.P(Create(path), run_time=2.0)

        mean_line = ax.plot(lambda x: x, color=GOLD, stroke_width=2.5)
        self.P(Create(mean_line), run_time=1.0)
        up = ax.plot(lambda x: x + np.sqrt(x), color=TEAL, stroke_width=2)
        dn = ax.plot(lambda x: max(x - np.sqrt(x), 0), color=TEAL, stroke_width=2)
        self.P(Create(up), Create(dn), run_time=1.2)

        labs = VGroup(
            Text("β t", font_size=24, color=GOLD),
            Text("± √(β t)", font_size=24, color=TEAL),
        ).arrange(RIGHT, buff=1.2)
        labs.move_to(DOWN * 3.0)
        self.show(labs, run_time=0.7)

        msg = Text(
            "Relative uncertainty of the rate estimate", font_size=26, color=MUTED
        ).move_to(UP * 2.75)
        self.show(msg, run_time=0.8)
        self.show(mt(r"\frac{\mathrm{SD}[N(t)/t]}{\beta}=\frac{1}{\sqrt{\beta t}}", size=29).move_to(UP * 2.06))
        self.W(1.5)

    # ------------------------------------------------------------- scene 2
    def seg_02a(self):
        self.show(self.hdr("2", "Thinning: retention multiplies the rate"), run_time=0.6)
        head = Text("A detector keeps each event with probability ξ", font_size=28, color=INK)
        head.move_to(UP * 2.55)
        self.show(head, run_time=0.8)

        rng = np.random.default_rng(3)
        xs = np.sort(rng.uniform(-5.4, 5.4, 15))
        base = Line(LEFT * 5.9, RIGHT * 5.9, color=MUTED, stroke_width=2).move_to(UP * 1.25)
        self.show(base, run_time=0.6)

        src = VGroup(*[Dot([x, 1.25, 0], radius=0.085, color=BLUE) for x in xs])
        self.P(LaggedStartMap(FadeIn, src, lag_ratio=0.06), run_time=1.3)

        keep = rng.random(len(xs)) < 0.5
        crosses = VGroup()
        kept = VGroup()
        for dot, k in zip(src, keep):
            if k:
                kept.add(dot.copy().set_color(GOLD))
            else:
                crosses.add(
                    VGroup(
                        Line(dot.get_center() + 0.13 * UL, dot.get_center() + 0.13 * DR, color=RED, stroke_width=2),
                        Line(dot.get_center() + 0.13 * UR, dot.get_center() + 0.13 * DL, color=RED, stroke_width=2),
                    )
                )
        self.P(LaggedStartMap(Create, crosses, lag_ratio=0.08), run_time=1.6)
        self.P(LaggedStartMap(Indicate, kept, lag_ratio=0.08, color=GOLD), run_time=1.6)

        base2 = Line(LEFT * 5.9, RIGHT * 5.9, color=MUTED, stroke_width=2).move_to(DOWN * 0.85)
        self.show(base2, run_time=0.5)
        out = VGroup(
            *[Dot([d.get_x(), -0.85, 0], radius=0.085, color=GOLD) for d in kept]
        )
        self.P(LaggedStartMap(FadeIn, out, lag_ratio=0.1), run_time=1.5)

        arrows = VGroup(
            *[
                DashedLine(d.get_center(), [d.get_x(), -0.85, 0], color=MUTED, stroke_width=1.2)
                for d in kept
            ]
        )
        self.P(LaggedStartMap(Create, arrows, lag_ratio=0.05), run_time=1.0)

        form = mt(
            r"\Pr(K=k)=e^{-\xi\beta t}\frac{(\xi\beta t)^k}{k!}", size=42
        ).move_to(DOWN * 2.05)
        conditional = mt(r"K\mid N=n\sim\operatorname{Binomial}(n,\xi),\qquad"
                         r"\Pr(K=k)=\sum_{n\ge k}\Pr(K=k\mid N=n)\Pr(N=n)", size=33
                        ).move_to(form)
        self.show(conditional)
        self.P(FadeOut(conditional), FadeIn(form))

        msg = Text("rate  β  →  ξ β", font_size=30, color=GOLD).move_to(DOWN * 2.95)
        self.show(msg, run_time=0.8)
        self.W(1.0)

    def seg_02b(self):
        self.show(self.hdr("2", "Superposition: rates add"), run_time=0.6)

        rng = np.random.default_rng(21)
        rates = [6.0, 3.0, 1.5]
        colors = [BLUE, TEAL, VIOLET]
        rows = VGroup()
        events = []
        for r, c, y in zip(rates, colors, [2.1, 1.15, 0.2]):
            line = Line(LEFT * 4.8, RIGHT * 4.8, color=MUTED, stroke_width=2).move_to(UP * y)
            times = np.sort(rng.uniform(-4.6, 4.6, rng.poisson(r * 2.2)))
            events.extend((x, c) for x in times)
            dots = VGroup(*(Dot([x, y, 0], radius=0.075, color=c) for x in times))
            label = Text(f"β = {r:g}", font_size=24, color=c).next_to(line, LEFT, buff=0.25)
            rows.add(VGroup(line, dots, label))
        self.P(LaggedStartMap(FadeIn, rows, lag_ratio=0.25), run_time=2.0)

        merged_line = Line(LEFT * 4.8, RIGHT * 4.8, color=MUTED, stroke_width=2).move_to(DOWN * 1.2)
        self.show(merged_line, run_time=0.5)

        merged = VGroup(
            *(Dot([x, -1.2, 0], radius=0.075, color=c) for x, c in sorted(events, key=lambda event: event[0]))
        )
        self.P(LaggedStartMap(FadeIn, merged, lag_ratio=0.02), run_time=1.8)

        arrow = Arrow(UP * 0.15, DOWN * 0.75, color=MUTED, stroke_width=2, buff=0)
        self.P(GrowArrow(arrow), run_time=0.6)

        form = mt(
            r"\beta_\Sigma=\sum_r \beta_r,\qquad G(z)=e^{\beta_\Sigma t(z-1)}",
            size=40,
        ).move_to(DOWN * 2.35)
        self.show(form, run_time=1.2)
        msg = Text(
            "The merged clock carries the sum of the rates.",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 3.2)
        self.show(msg, run_time=0.9)
        self.W(0.8)

    def seg_02c(self):
        self.show(self.hdr("2", "Racing clocks"), run_time=0.6)
        head = Text("Two clocks run in parallel — stop at the first one", font_size=28, color=INK)
        head.move_to(UP * 2.55)
        self.show(head, run_time=0.8)

        start = LEFT * 4.6 + UP * 1.35
        t1 = 5.2
        t2 = 3.1
        a1 = Arrow(start, start + RIGHT * t1, color=BLUE, stroke_width=5, buff=0)
        a2 = Arrow(start + DOWN * 1.6, start + DOWN * 1.6 + RIGHT * t2, color=TEAL, stroke_width=5, buff=0)
        l1 = Text("clock 1,  rate β₁", font_size=24, color=BLUE).next_to(a1, UP, buff=0.15)
        l2 = Text("clock 2,  rate β₂", font_size=24, color=TEAL).next_to(a2, UP, buff=0.15)
        self.P(GrowArrow(a1), GrowArrow(a2), run_time=1.8)
        self.show(l1, l2, run_time=0.7)

        win = Dot(start + DOWN * 1.6 + RIGHT * t2, color=GOLD, radius=0.12)
        ring = Circle(radius=0.28, color=GOLD, stroke_width=3).move_to(win)
        self.P(FadeIn(win), Create(ring), run_time=0.8)
        lab = Text("τ = min(T₁, T₂)", font_size=26, color=GOLD).next_to(ring, DOWN, buff=0.2)
        self.show(lab, run_time=0.7)

        form = VGroup(
            mt(r"\Pr(\tau>t)=e^{-(\beta_1+\beta_2)t}", size=38),
            mt(r"f_{\tau,J}(t,r)=\beta_\Sigma e^{-\beta_\Sigma t}\cdot\frac{\beta_r}{\beta_\Sigma}", size=38),
        ).arrange(DOWN, buff=0.35).move_to(DOWN * 2.1)
        self.show(form, run_time=1.3)
        msg = Text(
            "the winner's identity does not depend on the wait",
            font_size=25,
            color=MUTED,
        ).move_to(DOWN * 3.35)
        self.show(msg, run_time=0.9)
        self.W(0.8)

    def seg_02d(self):
        self.show(self.hdr("2", "Two independent draws"), run_time=0.6)

        c1 = RoundedRectangle(width=4.6, height=2.1, corner_radius=0.15, color=BLUE, stroke_width=3)
        c2 = RoundedRectangle(width=4.6, height=2.1, corner_radius=0.15, color=GOLD, stroke_width=3)
        c1.move_to(LEFT * 3.1 + UP * 0.6)
        c2.move_to(RIGHT * 3.1 + UP * 0.6)
        t1 = VGroup(
            Text("WHEN", font_size=26, color=BLUE, weight=BOLD),
            mt(r"\tau=-\frac{\ln U_1}{a_0}", size=40),
        ).arrange(DOWN, buff=0.35).move_to(c1)
        t2 = VGroup(
            Text("WHAT", font_size=26, color=GOLD, weight=BOLD),
            mt(r"\sum_{j\le r}a_j \;/\; a_0 > U_2", size=36),
        ).arrange(DOWN, buff=0.35).move_to(c2)
        self.show(c1, c2, run_time=1.2)
        self.show(t1, t2, run_time=1.2)

        plus = Text("+", font_size=54, color=INK).move_to(UP * 0.6)
        self.show(plus, run_time=0.5)

        example = VGroup(
            Text("Detect half of 6/s and all of 2/s", font_size=27, color=INK),
            mt(r"a_0=6/2+2=5\,\mathrm{s}^{-1},\quad \mathbb E[\tau]=0.2\,\mathrm{s}", size=34),
            mt(r"\Pr(J=1)=3/5,\qquad N(2\,\mathrm{s})\sim\mathrm{Poisson}(10)", size=34, color=GOLD),
        ).arrange(DOWN, buff=0.27).move_to(DOWN * 2.07)
        for row in example:
            self.show(row, run_time=0.8)
        self.W(2.0)

    # ------------------------------------------------------------- scene 3
    def seg_03a(self):
        self.show(self.hdr("3", "Myosin-V under a fluorescent label"), run_time=0.6)

        actin = Line(LEFT * 6.1, RIGHT * 6.1, color=MUTED, stroke_width=12).move_to(UP * 2.0)
        ticks = VGroup(
            *[
                Line(UP * 0.12, DOWN * 0.12, color=BG, stroke_width=3).move_to(
                    [x, 2.0, 0]
                )
                for x in np.arange(-6.0, 6.05, 0.5)
            ]
        )
        self.show(actin, run_time=0.8)
        self.show(ticks, run_time=0.5)

        front = Circle(radius=0.23, color=BLUE, fill_opacity=0.75, stroke_width=2).move_to([0.5, 2.0, 0])
        rear = Circle(radius=0.23, color=BLUE, fill_opacity=0.75, stroke_width=2).move_to([-0.5, 2.0, 0])
        self.show(front, rear, run_time=0.9)

        stalk = Line([0, 2.0, 0], [0.35, 0.55, 0], color=MUTED, stroke_width=5)
        cargo = RoundedRectangle(width=0.9, height=0.55, corner_radius=0.1, color=VIOLET, fill_opacity=0.7).move_to([0.45, 0.3, 0])
        self.show(stalk, cargo, run_time=0.9)

        dye = Dot([-0.5, 2.0, 0], radius=0.12, color=GOLD)
        halo = Circle(radius=0.26, color=GOLD, stroke_width=2, stroke_opacity=0.6).move_to([-0.5, 2.0, 0])
        self.P(FadeIn(dye), Create(halo), run_time=0.8)
        self.P(Indicate(halo, color=GOLD, scale_factor=1.8), run_time=1.2)

        lab = Text("Fluorescent dye", font_size=24, color=GOLD).next_to(halo, LEFT, buff=0.35).shift(DOWN * 0.34)
        self.show(lab, run_time=0.6)

        arrow37 = DoubleArrow([-0.5, 1.55, 0], [0.5, 1.55, 0], color=GREEN, stroke_width=2, buff=0)
        l37 = Text("37 nm", font_size=20, color=GREEN).next_to(arrow37, DOWN, buff=0.1)
        self.show(arrow37, l37, run_time=0.7)
        rng = np.random.default_rng(14)
        cloud_center = LEFT * 3.4 + DOWN * 1.65
        photon_hits = rng.normal(scale=0.62, size=(110, 2))
        cloud = VGroup(*(Dot(cloud_center + [x, y, 0], radius=0.026, color=GOLD, fill_opacity=0.48)
                         for x, y in photon_hits))
        self.show(cloud)
        x, y = photon_hits.mean(axis=0)
        center = Dot(cloud_center + [x, y, 0], color=INK, radius=0.075)
        self.show(center, Text("Estimated center", font_size=20, color=INK).next_to(center, DOWN, buff=0.3))
        self.show(mt(r"\text{Localization uncertainty}\sim \frac{\sigma_{\rm PSF}}{\sqrt{N_\gamma}}", 36)
                  .move_to([2.1, -1.15, 0]))
        self.show(Text("Step-size precision < 1.5 nm at 0.5 s temporal resolution", font_size=21, color=MUTED)
                  .move_to([1.7, -2.6, 0]))

    def seg_03b(self):
        self.show(self.hdr("3", "What the dye geometry measures"), run_time=0.6)

        actin = Line(LEFT * 6.1, RIGHT * 6.1, color=MUTED, stroke_width=12).move_to(UP * 1.8)
        self.show(actin, run_time=0.5)
        h1 = Circle(radius=0.23, color=BLUE, fill_opacity=0.75, stroke_width=2).move_to([-1.0, 1.8, 0])
        h2 = Circle(radius=0.23, color=BLUE, fill_opacity=0.75, stroke_width=2).move_to([1.0, 1.8, 0])
        dye = Dot([-1.0, 1.8, 0], radius=0.12, color=GOLD)
        self.show(h1, h2, dye, run_time=0.7)

        mid = DashedLine([0, 2.45, 0], [0, 1.43, 0], color=MUTED, stroke_width=1.5)
        self.show(mid, run_time=0.5)

        xleft = DoubleArrow([-1.0, 2.45, 0], [0, 2.45, 0], color=GOLD, stroke_width=2, buff=0)
        xl = mt(r"x", size=30, color=GOLD).next_to(xleft, UP, buff=0.08)
        self.show(xleft, xl, run_time=0.6)

        arc = ArcBetweenPoints([-1.0, 1.8, 0], [3.0, 1.8, 0], angle=-PI / 2.6)
        arc.set_color(TEAL)
        self.P(Create(arc), run_time=1.0)
        self.P(MoveAlongPath(dye, arc), MoveAlongPath(h1, arc), mid.animate.shift(RIGHT * 2), run_time=1.8)
        l74 = Text("≈ 74 nm", font_size=22, color=TEAL).move_to([1.0, 1.18, 0])
        self.show(l74, run_time=0.6)

        second_step = ArcBetweenPoints([1.0, 1.8, 0], [5.0, 1.8, 0], angle=-PI / 3.5, color=BLUE)
        self.P(MoveAlongPath(h2, second_step), mid.animate.shift(RIGHT * 4), run_time=1.2)
        note = Text("the other head steps: dye barely moves", font_size=22, color=MUTED)
        note.move_to([1.8, 0.58, 0])
        self.show(note, run_time=0.7)

        inc = mt(
            r"\Delta x=37+2x \quad\text{and}\quad \Delta x=37-2x",
            size=40,
        ).move_to(DOWN * 1.0)
        self.show(inc, run_time=1.1)
        nums = Text(
            "Yildiz 2003:  52 / 23 nm    and   42 / 33 nm   (plus clean 74 nm runs)",
            font_size=24,
            color=GOLD,
        ).move_to(DOWN * 2.1)
        self.show(nums, run_time=0.9)
        self.W(0.8)

    def seg_03c(self):
        self.show(self.hdr("3", "Dwell histograms: resolved vs. hidden steps"), run_time=0.6)

        left = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 1.1, 0.25],
            x_length=5.0,
            y_length=2.6,
            axis_config=AX,
            tips=False,
        ).move_to(LEFT * 3.5 + UP * 0.1)
        right = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 1.1, 0.25],
            x_length=5.0,
            y_length=2.6,
            axis_config=AX,
            tips=False,
        ).move_to(RIGHT * 3.5 + UP * 0.1)
        self.show(left, right, mt(r"f(t)/\beta", 23).next_to(left.y_axis, LEFT),
                  mt(r"f(t)/\beta", 23).next_to(right.y_axis, LEFT), run_time=1.0)

        c1 = left.plot(lambda x: np.exp(-x), color=BLUE, stroke_width=4)
        c2 = right.plot(lambda x: x * np.exp(-x), color=GOLD, stroke_width=4)
        self.P(Create(c1), Create(c2), run_time=2.0)

        t1 = Text("both steps resolved", font_size=24, color=BLUE).next_to(left, UP, buff=0.25)
        t2 = Text("only the large steps", font_size=24, color=GOLD).next_to(right, UP, buff=0.25)
        self.show(t1, t2, run_time=0.8)

        x1 = Text("β t", font_size=22, color=MUTED).next_to(left.x_axis.get_right(), RIGHT, buff=0.12)
        x2 = Text("β t", font_size=22, color=MUTED).next_to(right.x_axis.get_right(), RIGHT, buff=0.12)
        self.show(x1, x2, run_time=0.5)

        mode = DashedLine(right.c2p(1, 0), right.c2p(1, np.exp(-1)), color=TEAL, stroke_width=2)
        self.P(Create(mode), run_time=0.8)
        ml = Text("peak at β t = 1", font_size=20, color=TEAL).next_to(right.c2p(1, 0), DOWN, buff=0.15)
        self.show(ml, run_time=0.6)

        zero = Text("Short dwells are suppressed", font_size=23, color=GOLD).next_to(right, DOWN, buff=0.75)
        self.show(zero, run_time=0.7)

        msg = Text(
            "One-step and two-step model densities on the same scale",
            font_size=25,
            color=MUTED,
        ).move_to(DOWN * 2.55)
        self.show(msg, run_time=0.9)
        self.W(0.8)

    def seg_03d(self):
        self.show(self.hdr("3", "Convolving two waits"), run_time=0.6)

        # two waits laid end to end
        base = Line(LEFT * 4.6, LEFT * 4.6 + RIGHT * 9.2, color=MUTED, stroke_width=2).move_to(UP * 2.5)
        self.show(base, run_time=0.5)
        s1 = 3.0
        s2 = 2.2
        b1 = Line(LEFT * 4.6 + UP * 2.5, LEFT * 4.6 + RIGHT * s1 + UP * 2.5, color=BLUE, stroke_width=8)
        b2 = Line(LEFT * 4.6 + RIGHT * s1 + UP * 2.5, LEFT * 4.6 + RIGHT * (s1 + s2) + UP * 2.5, color=TEAL, stroke_width=8)
        self.P(Create(b1), run_time=0.8)
        self.P(Create(b2), run_time=0.8)
        l1 = mt(r"T_1", size=28, color=BLUE).next_to(b1, UP, buff=0.12)
        l2 = mt(r"T_2", size=28, color=TEAL).next_to(b2, UP, buff=0.12)
        lt = mt(r"T_1+T_2", size=30, color=GOLD).next_to(b2, RIGHT, buff=0.25)
        self.show(l1, l2, lt, run_time=0.7)

        conv = mt(
            r"f_2(t)=\int_0^t\beta e^{-\beta s}\,\beta e^{-\beta(t-s)}\,ds"
            r"=\beta^2 t\,e^{-\beta t}",
            size=40,
        ).move_to(DOWN * 0.35)
        self.show(conv, run_time=1.2)
        self.P(Indicate(conv, color=GOLD, scale_factor=1.03), run_time=1.0)

        erl = mt(
            r"f_m(t)=\frac{\beta^m t^{m-1}e^{-\beta t}}{(m-1)!},\qquad "
            r"\mathrm{CV}=\frac{1}{\sqrt{m}}",
            size=38,
        ).move_to(DOWN * 1.75)
        self.show(erl, run_time=1.1)

        msg = Text(
            "The relative spread falls even as the absolute standard deviation grows.",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 2.95)
        self.show(msg, run_time=0.9)
        self.W(0.8)

    def seg_03e(self):
        self.show(self.hdr("3", "Hidden step or random loss?"), run_time=0.6)

        rows = VGroup()
        data = [
            ("", "mean dwell", "peak", "spread", MUTED),
            ("two sequential steps", "8 s", "4 s", "5.7 s", GOLD),
            ("random loss of half", "8 s", "0 s", "8 s", GOLD),
        ]
        for i, (a, b, c, d, col) in enumerate(data):
            y = 1.85 - i * 0.8
            rows.add(Text(a, font_size=23, color=INK if i else MUTED).move_to([-3.5, y, 0]))
            rows.add(Text(b, font_size=23, color=col).move_to([-0.1, y, 0]))
            rows.add(Text(c, font_size=23, color=col).move_to([2.3, y, 0]))
            rows.add(Text(d, font_size=23, color=col).move_to([4.3, y, 0]))
        self.show(rows, run_time=1.6, lag=0.06)

        rule = Line([-5.0, 1.42, 0], [5.0, 1.42, 0], color=MUTED, stroke_width=1.5)
        self.P(Create(rule), run_time=0.6)

        msg = Text(
            "same mean, different shape: you need the dwell statistics",
            font_size=25,
            color=MUTED,
        ).move_to(DOWN * 0.55)
        self.show(msg, run_time=0.9)

        recipe = VGroup(
            Text("1.  which events does the instrument record, and which are hidden?", font_size=24, color=INK),
            Text("2.  parallel clocks → take the minimum;  sequential stages → add and convolve", font_size=24, color=INK),
            Text("3.  compare mean, CV, and the behaviour near zero", font_size=24, color=INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(DOWN * 2.1)
        self.show(recipe, run_time=1.4, lag=0.2)
        self.W(4)
        uneven = mt(r"f(t)=\frac{\beta_1\beta_2}{\beta_2-\beta_1}"
                    r"\left(e^{-\beta_1t}-e^{-\beta_2t}\right),\quad \beta_1\ne\beta_2", 38, GOLD)
        uneven.move_to(DOWN * 1.8)
        self.P(FadeOut(recipe), FadeIn(uneven))
        prompt = self.caption("What happens to the dwell density as the second stage speeds up?", y=-2.95)
        self.show(prompt)
        self.W(2.2)
        # The graph, sweep, and reveal form one continuous visual beat.
        self.pad = 0
        self.P(FadeOut(VGroup(rows, rule, msg, uneven, prompt)), run_time=0.7)

        axes = Axes(x_range=[0, 6, 1], y_range=[0, 1.1, 0.25],
                    x_length=8, y_length=3.4, axis_config=AX, tips=False)
        axis_labels = axes.get_axis_labels(mt(r"\beta_1 t", 30), mt(r"f(t)/\beta_1", 30))
        ratio = ValueTracker(1)
        limit = axes.plot(lambda x: np.exp(-x), color=TEAL, stroke_width=2)
        density = always_redraw(lambda: axes.plot(
            lambda x: ratio.get_value() * np.exp(-x) * (
                x if ratio.get_value() == 1
                else -np.expm1(-(ratio.get_value()-1)*x)/(ratio.get_value()-1)
            ), color=GOLD, stroke_width=4,
        ))
        ratio_display = VGroup(mt(r"\beta_2/\beta_1 =", 31),
                               DecimalNumber(1, num_decimal_places=1, font_size=31))
        ratio_display.arrange(RIGHT).to_corner(UR, buff=0.55)
        ratio_display[1].add_updater(lambda number: number.set_value(ratio.get_value()))
        self.show(axes, axis_labels, density, ratio_display)
        self.P(Create(limit), run_time=0.8)
        self.P(ratio.animate.set_value(24), run_time=5)
        density.clear_updaters()
        ratio_display[1].clear_updaters()
        self.show(self.caption("Fast second stage → the slow exponential controls the dwell.", y=-2.95))
        self.W(1.2)

    # ------------------------------------------------------------- scene 4
    def seg_04a(self):
        self.show(self.hdr("4", "Maximum entropy: the setup"), run_time=0.6)

        intro = Text(
            "You know the support and the mean. Which density should you write?",
            font_size=26,
            color=INK,
        ).move_to(UP * 2.55)
        self.show(intro, run_time=0.9)

        ent = mt(
            r"h[p]=-\int_S p\ln p\,d\nu,\qquad \int_S p\,d\nu=1,\qquad "
            r"\int_S p f_j\,d\nu=c_j",
            size=40,
        ).move_to(UP * 1.1)
        self.show(ent, run_time=1.3)

        lag = mt(
            r"\mathcal{L}[p]=h[p]-\lambda_0\left(\int p\,d\nu-1\right)"
            r"-\sum_j\lambda_j\left(\int p f_j\,d\nu-c_j\right)",
            size=38,
        ).move_to(DOWN * 0.2)
        self.show(lag, run_time=1.2)

        var = mt(
            r"\left.\frac{d\mathcal{L}}{d\varepsilon}\right|_{\varepsilon=0}"
            r"=-\int \eta\left[\ln p+1+\lambda_0+\sum_j\lambda_j f_j\right]d\nu=0",
            size=36,
        ).move_to(DOWN * 1.55)
        self.show(var, run_time=1.2)

        msg = Text(
            "the bracket must vanish for every interior variation",
            font_size=25,
            color=GOLD,
        ).move_to(DOWN * 2.75)
        self.show(msg, run_time=0.9)
        self.W(1.0)

    def seg_04b(self):
        self.show(self.hdr("4", "Support and constraints pick the density"), run_time=0.6)

        def panel(center, title, constraint, xr, yr, fn, color, xl="x", yl="p"):
            ax = Axes(
                x_range=xr,
                y_range=yr,
                x_length=2.7,
                y_length=1.55,
                axis_config=AX,
                tips=False,
            ).move_to(center + DOWN * 0.25)
            g = ax.plot(fn, color=color, stroke_width=3.5, x_range=[xr[0] + 1e-3, xr[1] - 1e-3])
            t = Text(title, font_size=23, color=color).next_to(ax, UP, buff=0.42)
            c = Text(constraint, font_size=19, color=MUTED).next_to(ax, DOWN, buff=0.22)
            return VGroup(ax, g, t, c)

        p1 = panel(
            LEFT * 4.3 + UP * 0.4,
            "uniform",
            "support [a, b], no moments",
            [0, 1, 0.5],
            [0, 1.5, 0.5],
            lambda x: 1.0,
            BLUE,
        )
        p2 = panel(
            ORIGIN + UP * 0.4,
            "exponential",
            "support [0, ∞), mean μ",
            [0, 2, 0.5],
            [0, 2.2, 1],
            lambda x: 2.0 * np.exp(-2.0 * x),
            GOLD,
        )
        p3 = panel(
            RIGHT * 4.3 + UP * 0.4,
            "Gaussian",
            "all of ℝ, mean and variance",
            [-1.6, 1.6, 0.8],
            [0, 1.15, 0.5],
            lambda x: np.exp(-x**2 / (2 * 0.16)) / sqrt(2 * PI * 0.16),
            TEAL,
        )

        self.show(p1, run_time=1.6)
        self.show(p2, run_time=1.6)
        self.show(p3, run_time=1.6)

        res = VGroup(
            mt(r"p=\frac{1}{b-a}", size=32, color=BLUE),
            mt(r"p(t)=\frac{1}{\mu}e^{-t/\mu}", size=32, color=GOLD),
            mt(r"p(x)=\frac{e^{-(x-\mu)^2/2\sigma^2}}{\sqrt{2\pi}\sigma}", size=32, color=TEAL),
        ).arrange(RIGHT, buff=0.55)
        res.move_to(DOWN * 2.35)
        self.show(res, run_time=1.5, lag=0.2)

        msg = self.caption("On the nonnegative integers with fixed mean, the maximizer is geometric.", y=-3.19, size=24)
        self.show(msg, run_time=0.9)
        self.W(0.8)

    def seg_04c(self):
        self.show(self.hdr("4", "The exponential family"), run_time=0.6)

        box = mt(
            r"p_*(x)=Z^{-1}\exp\left[-\sum_{j=1}^{k}\lambda_j f_j(x)\right]",
            size=48,
            color=GOLD,
        ).move_to(UP * 1.9)
        frame = SurroundingRectangle(box, color=GOLD, buff=0.25, stroke_width=2)
        self.show(box, run_time=1.2)
        self.P(Create(frame), run_time=0.8)

        z = mt(
            r"Z=\int_S e^{-\sum_j\lambda_j f_j(x)}\,d\nu(x),\qquad "
            r"c_j=-\partial_{\lambda_j}\ln Z",
            size=38,
        ).move_to(UP * 0.35)
        self.show(z, run_time=1.2)

        maximum = mt(r"h[p_*]-h[q]=D_{\rm KL}(q\Vert p_*)\geq 0"
                     r"\qquad (q\text{ satisfies the constraints})", 32, TEAL)
        maximum.move_to(DOWN * 1.55)
        self.show(maximum)

        c1 = RoundedRectangle(width=5.6, height=1.5, corner_radius=0.12, color=VIOLET, stroke_width=2)
        c2 = RoundedRectangle(width=5.6, height=1.5, corner_radius=0.12, color=TEAL, stroke_width=2)
        c1.move_to(LEFT * 3.15 + DOWN * 1.55)
        c2.move_to(RIGHT * 3.15 + DOWN * 1.55)
        t1 = VGroup(
            Text("phase θ on a circle", font_size=22, color=VIOLET),
            Text("averages of cos θ and sin θ  →  von Mises", font_size=20, color=MUTED),
        ).arrange(DOWN, buff=0.15).move_to(c1)
        t2 = VGroup(
            Text("positive x, moments of ln x", font_size=22, color=TEAL),
            Text("→  log-normal", font_size=20, color=MUTED),
        ).arrange(DOWN, buff=0.15).move_to(c2)
        self.P(FadeOut(maximum), FadeIn(VGroup(c1, c2)), run_time=1.0)
        self.show(t1, t2, run_time=1.1)

        msg = Text(
            "state the support, the reference measure, and the real constraints",
            font_size=24,
            color=INK,
        ).move_to(DOWN * 3.05)
        self.show(msg, run_time=0.9)
        self.W(1.0)

    # ------------------------------------------------------------- scene 5
    def seg_05a(self):
        self.show(self.hdr("5", "The clocked random walk"), run_time=0.6)

        ax = Axes(
            x_range=[-12, 12, 2],
            y_range=[0, 0.32, 0.1],
            x_length=8.4,
            y_length=2.4,
            axis_config=AX,
            tips=False,
        ).move_to(UP * 1.1)
        self.show(ax, mt(r"\Pr(X=dL)", 23).next_to(ax, LEFT, buff=0.13),
                  mt(r"d=X/L", 25).next_to(ax.x_axis, RIGHT, buff=0.13), run_time=0.9)

        n = 12
        p = 0.5
        bars = VGroup()
        for k in range(-n, n + 1, 2):
            j = (n + k) // 2
            prob = comb(n, j) * p**n
            if prob < 1e-4:
                continue
            top = ax.c2p(k, prob)
            bot = ax.c2p(k, 0)
            bar = Rectangle(
                width=0.34,
                height=top[1] - bot[1],
                color=BLUE,
                fill_opacity=0.85,
                stroke_width=1,
            )
            bar.move_to([top[0], bot[1] + (top[1] - bot[1]) / 2, 0])
            bars.add(bar)
        self.P(LaggedStartMap(GrowFromEdge, bars, edge=DOWN, lag_ratio=0.05), run_time=1.8)

        t1 = Text("clocked: n = ⌊β t⌋ steps, ± L with equal probability", font_size=24, color=BLUE)
        t1.move_to(UP * 2.85)
        self.show(t1, run_time=0.8)

        form = VGroup(
            mt(r"X=L\sum_{i=1}^{n}S_i,\quad \mathbb E[X]=0", size=34),
            mt(r"\operatorname{Var}(X)=L^2 n", size=34, color=BLUE),
        ).arrange(RIGHT, buff=1.2).move_to(DOWN * 0.75)
        self.show(form, run_time=1.0)

        msg = Text(
            "only sites of the same parity as n are reachable",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 1.85)
        self.show(msg, run_time=0.9)
        self.W(1.0)

    def seg_05b(self):
        self.show(self.hdr("5", "The continuous-time random walk"), run_time=0.6)

        ax = Axes(
            x_range=[-12, 12, 2],
            y_range=[0, 0.32, 0.1],
            x_length=8.4,
            y_length=2.4,
            axis_config=AX,
            tips=False,
        ).move_to(UP * 1.1)
        self.show(ax, mt(r"\Pr(X=dL)", 23).next_to(ax, LEFT, buff=0.13),
                  mt(r"d=X/L", 25).next_to(ax.x_axis, RIGHT, buff=0.13), run_time=0.9)

        m = 6.0
        bars = VGroup()
        for d in range(-12, 13):
            s = 0.0
            for k in range(0, 40):
                s += m ** (2 * k + abs(d)) / (factorial(k) * factorial(k + abs(d)))
            prob = exp(-2 * m) * s
            if prob < 1e-4:
                continue
            top = ax.c2p(d, prob)
            bot = ax.c2p(d, 0)
            bar = Rectangle(
                width=0.34,
                height=top[1] - bot[1],
                color=TEAL,
                fill_opacity=0.85,
                stroke_width=1,
            )
            bar.move_to([top[0], bot[1] + (top[1] - bot[1]) / 2, 0])
            bars.add(bar)
        self.P(LaggedStartMap(GrowFromEdge, bars, edge=DOWN, lag_ratio=0.04), run_time=1.8)

        t1 = Text("independent Poisson clocks at rate β/2 for right and left", font_size=24, color=TEAL)
        t1.move_to(UP * 2.85)
        self.show(t1, run_time=0.8)

        form = VGroup(
            mt(r"\operatorname{Var}(X)=L^2\beta t=2Dt", size=34, color=TEAL),
            mt(r"D=\frac{L^2\beta}{2}", size=36, color=GOLD),
        ).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.75)
        self.show(form, run_time=1.2)

        self.show(mt(r"X=L(N_+-N_-),\quad \operatorname{Var}(N_+-N_-)=\operatorname{Var}(N_+)+\operatorname{Var}(N_-)", 31)
                  .move_to(DOWN * 1.85))
        self.show(self.caption("Zero mean displacement can coexist with a growing spread.", y=-2.7))
        self.W(1.0)

    def seg_05c(self):
        self.show(self.hdr("5", "Same variance, different process"), run_time=0.6)

        left = RoundedRectangle(width=5.8, height=2.3, corner_radius=0.15, color=BLUE, stroke_width=2)
        right = RoundedRectangle(width=5.8, height=2.3, corner_radius=0.15, color=TEAL, stroke_width=2)
        left.move_to(LEFT * 3.15 + UP * 1.0)
        right.move_to(RIGHT * 3.15 + UP * 1.0)
        t1 = VGroup(
            Text("clocked", font_size=24, color=BLUE, weight=BOLD),
            Text("exactly n steps by time t", font_size=21, color=INK),
            Text("one parity only", font_size=21, color=INK),
            mt(r"\text{fixed gap }1/\beta", size=28),
        ).arrange(DOWN, buff=0.18).move_to(left)
        t2 = VGroup(
            Text("random times", font_size=24, color=TEAL, weight=BOLD),
            Text("a random number of steps", font_size=21, color=INK),
            Text("either parity", font_size=21, color=INK),
            mt(r"\Pr(\text{no step by }t)=e^{-\beta t}", size=28, color=INK),
        ).arrange(DOWN, buff=0.18).move_to(right)
        self.show(left, right, run_time=1.1)
        self.show(t1, t2, run_time=1.2)

        msg = Text(
            "variance ∝ t says diffusive; short-time event data separates the clocks",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 1.6)
        self.show(msg, run_time=0.9)
        self.W(1.2)

    # ------------------------------------------------------------- scene 6
    def seg_06a(self):
        self.show(self.hdr("6", "Choosing the state"), run_time=0.6)

        defn = Text(
            "The future depends on the past only through the present state.",
            font_size=27,
            color=INK,
        ).move_to(UP * 2.55)
        self.show(defn, run_time=1.0)

        cards = VGroup()
        texts = [
            ("mechanics", "Position and momentum", BLUE),
            ("two-stage dwell", "Current stage", GOLD),
            ("slow promoter", "Copy count and\npromoter activity", TEAL),
        ]
        for i, (title, body, col) in enumerate(texts):
            r = RoundedRectangle(width=3.9, height=2.0, corner_radius=0.12, color=col, stroke_width=2)
            g = VGroup(
                Text(title, font_size=23, color=col, weight=BOLD),
                Text(body, font_size=19, color=MUTED, line_spacing=1.1),
            ).arrange(DOWN, buff=0.2).move_to(r)
            cards.add(VGroup(r, g))
        cards.arrange(RIGHT, buff=0.45).move_to(UP * 0.2)
        self.P(LaggedStartMap(FadeIn, cards, lag_ratio=0.25), run_time=2.2)

        msg = Text(
            "With fixed positive rates at a state, the holding time is exponential.",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 2.2)
        self.show(msg, run_time=0.9)
        self.W(1.0)

    def seg_06b(self):
        self.show(self.hdr("6", "The immigration-death network"), run_time=0.6)

        rxn = mt(
            r"\varnothing \xrightarrow{\ \beta_s\ } X \xrightarrow{\ k_\phi\ } \varnothing",
            size=54,
        ).move_to(UP * 2.35)
        self.show(rxn, run_time=1.2)

        nodes = VGroup()
        for i, lab in enumerate([r"\ell-1", r"\ell", r"\ell+1"]):
            c = Circle(radius=0.42, color=BLUE, stroke_width=2)
            if i == 1:
                c.set_fill(BLUE, opacity=0.18)
            c.move_to([(i - 1) * 2.6, 0.35, 0])
            nodes.add(VGroup(c, mt(lab, size=34).move_to(c)))
        self.show(nodes, run_time=1.1, lag=0.2)

        top1 = CurvedArrow(nodes[0].get_top(), nodes[1].get_top(), angle=-PI / 2.6, color=GREEN, stroke_width=3)
        top2 = CurvedArrow(nodes[1].get_top(), nodes[2].get_top(), angle=-PI / 2.6, color=GREEN, stroke_width=3)
        bot1 = CurvedArrow(nodes[1].get_bottom(), nodes[0].get_bottom(), angle=-PI / 2.6, color=RED, stroke_width=3)
        bot2 = CurvedArrow(nodes[2].get_bottom(), nodes[1].get_bottom(), angle=-PI / 2.6, color=RED, stroke_width=3)
        self.P(Create(top1), Create(top2), Create(bot1), Create(bot2), run_time=1.8)

        lab = VGroup(
            mt(r"\beta_s", size=30, color=GREEN).move_to([-1.3, 1.55, 0]),
            mt(r"\beta_s", size=30, color=GREEN).move_to([1.3, 1.55, 0]),
            mt(r"k_\phi\,\ell", size=30, color=RED).move_to([-1.3, -0.85, 0]),
            mt(r"k_\phi(\ell+1)", size=30, color=RED).move_to([1.3, -0.85, 0]),
        )
        self.show(lab, run_time=1.0)

        msg = VGroup(
            Text("ℓ molecules ⇒ ℓ independent clearance clocks race", font_size=23, color=MUTED),
            Text("synthesis has the same rate at every state; clearance switches off at ℓ = 0", font_size=23, color=MUTED),
        ).arrange(DOWN, buff=0.18).move_to(DOWN * 2.4)
        self.show(msg, run_time=1.2, lag=0.15)
        self.show(mt(
            r"(q_{+},q_{-},q_0)=(\beta_s\Delta t,\ k_\phi\ell\Delta t,\ 1-(\beta_s+k_\phi\ell)\Delta t)"
            r"+o(\Delta t)", size=30,
        ).move_to(DOWN * 3.22))
        self.W(0.8)

    def seg_06c(self):
        self.show(self.hdr("6", "Ensemble mean and relaxation"), run_time=0.6)

        ax = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 9, 2],
            x_length=6.0,
            y_length=3.3,
            axis_config=AX,
            tips=False,
        ).move_to(LEFT * 3.4 + DOWN * 0.1)
        self.show(ax, Text("Time (min)", font_size=20, color=MUTED).next_to(ax, DOWN),
                  Text("Copy number", font_size=20, color=MUTED).next_to(ax, UP), run_time=0.9)

        bs, kphi = 2.0, 0.5
        mstar = bs / kphi
        rng = np.random.default_rng(5)
        paths = VGroup()
        for _ in range(5):
            t, n = 0.0, 6
            corners = [ax.c2p(0, n)]
            prev = n
            while t < 5.0:
                a0 = bs + kphi * n
                t += rng.exponential(1.0 / a0)
                if t > 5.0:
                    break
                if rng.random() < bs / a0:
                    n += 1
                else:
                    n = max(n - 1, 0)
                corners += [ax.c2p(t, prev), ax.c2p(t, n)]
                prev = n
            corners.append(ax.c2p(5.0, prev))
            paths.add(step_graph(ax, corners, color=MUTED, width=1.6))
        self.P(LaggedStartMap(Create, paths, lag_ratio=0.2), run_time=2.5)

        mean = ax.plot(
            lambda t: mstar + (6 - mstar) * np.exp(-kphi * t),
            color=GOLD,
            stroke_width=4,
        )
        self.P(Create(mean), run_time=1.5)
        star = DashedLine(ax.c2p(0, mstar), ax.c2p(5, mstar), color=TEAL, stroke_width=2)
        self.P(Create(star), run_time=0.7)
        slab = mt(r"M_*=\beta_s/k_\phi", size=26, color=TEAL).next_to(
            ax.c2p(5, mstar), RIGHT, buff=0.15
        )
        self.show(slab, run_time=0.6)

        eq = VGroup(
            mt(r"\dot M=\beta_s-k_\phi M", size=40, color=GOLD),
            mt(r"M(t)=M_*+\left[M(0)-M_*\right]e^{-k_\phi t}", size=32),
        ).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.0 + UP * 1.4)
        self.show(eq, run_time=1.3)
        self.show(mt(r"\frac{d}{dt}(M-M_*)=-k_\phi(M-M_*)", size=31).move_to(RIGHT * 3.8))
 
        note = Text(
            "nonlinear propensities do not close:\nY(Y−1) pulls in the second moment",
            font_size=21,
            color=MUTED,
            line_spacing=1.15,
        ).move_to(RIGHT * 4.0 + DOWN * 1.5)
        self.show(note, run_time=0.9)
        self.W(0.8)

    # ------------------------------------------------------------- scene 7
    def seg_07a(self):
        self.show(self.hdr("7", "Gillespie's direct method"), run_time=0.6)

        head = Text("At state y, evaluate every propensity and sum them", font_size=26, color=INK)
        head.move_to(UP * 2.65)
        self.show(head, run_time=0.9)

        bs, kphi, ell = 2.0, 0.5, 6
        a_s = bs
        a_c = kphi * ell
        a0 = a_s + a_c
        x0, x1 = -5.0, 5.0
        y = 1.5
        f = a_s / a0
        xm = x0 + (x1 - x0) * f
        seg1 = Rectangle(width=xm - x0, height=0.62, color=GREEN, fill_opacity=0.7, stroke_width=2)
        seg1.move_to([(x0 + xm) / 2, y, 0])
        seg2 = Rectangle(width=x1 - xm, height=0.62, color=RED, fill_opacity=0.7, stroke_width=2)
        seg2.move_to([(xm + x1) / 2, y, 0])
        self.P(GrowFromEdge(seg1, LEFT), GrowFromEdge(seg2, RIGHT), run_time=1.5)
        self.show(
            mt(r"a_s=2", size=28, color=GREEN).move_to([-3.0, y, 0]),
            mt(r"k_\phi\ell=3", size=28, color=RED).move_to([2.6, y, 0]),
            run_time=0.8,
        )
        total = mt(r"a_0=\beta_s+k_\phi\ell=5\ \mathrm{min}^{-1}", size=28).move_to(UP * 0.65)
        self.show(total, run_time=0.8)

        u = 0.6
        xu = x0 + (x1 - x0) * u
        mark = Line([xu, y + 0.55, 0], [xu, y - 0.55, 0], color=GOLD, stroke_width=4)
        self.P(Create(mark), run_time=0.8)
        ulab = mt(r"U_2", size=28, color=GOLD).next_to(mark, DOWN, buff=0.2)
        self.show(ulab, run_time=0.6)

        alg = VGroup(
            mt(r"\tau=-\frac{\ln U_1}{a_0}", size=36, color=BLUE),
            mt(r"J=\min\left\{r:\ \frac{\sum_{j\le r}a_j}{a_0}>U_2\right\}", size=34, color=GOLD),
        ).arrange(RIGHT, buff=0.9).move_to(DOWN * 1.45)
        self.show(alg, run_time=1.4)

        msg = Text(
            "advance time by τ, apply reaction J, recompute the propensities",
            font_size=24,
            color=MUTED,
        ).move_to(DOWN * 2.75)
        self.show(msg, run_time=0.9)
        self.W(1.0)

    def seg_07b(self):
        self.show(self.hdr("7", "One simulation update by hand"), run_time=0.6)

        given = VGroup(
            mt(r"\beta_s=2\ \mathrm{min}^{-1},\quad k_\phi=0.5\ \mathrm{min}^{-1},\quad \ell=6", size=34),
            mt(r"a_0=2+0.5\times 6=5\ \mathrm{min}^{-1}", size=34, color=BLUE),
            mt(r"U_1=0.5,\quad \tau=\frac{\ln 2}{5}\approx 0.139\ \mathrm{min}", size=34, color=BLUE),
        ).arrange(DOWN, buff=0.4).move_to(UP * 1.2)
        self.P(LaggedStartMap(FadeIn, given, lag_ratio=0.3), run_time=2.0)

        msg = VGroup(
            Text("synthesis owns the first 2/5 = 0.4 of the unit interval", font_size=24, color=GREEN),
            Text("U₂ = 0.60 falls in the clearance interval  →  ℓ becomes 5", font_size=24, color=RED),
            Text("the new total rate is 2 + 0.5 × 5 = 4.5 min⁻¹", font_size=24, color=MUTED),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 1.3)
        self.show(msg, run_time=1.4, lag=0.2)

        pred = mt(r"M(0)=6\quad\Rightarrow\quad M(t)=4+2e^{-0.5t}", 33, GOLD).move_to(DOWN * 2.9)
        self.show(pred, run_time=0.9)
        self.W(0.8)

    def seg_07c(self, show_steady=True):
        self.show(self.hdr("7", "The master equation"))
        self.show(mt(r"P_\ell(t)=\Pr(Y(t)=\ell)", size=35).move_to(UP * 2.55))
        nodes = {}
        for index, label in enumerate((r"\ell-1", r"\ell", r"\ell+1")):
            node = Circle(radius=0.45, color=BLUE, fill_opacity=0.16 if index == 1 else 0)
            node.move_to([(index - 1) * 3.8, 1.2, 0])
            nodes[index] = VGroup(node, mt(label, 29).move_to(node))
        self.show(*nodes.values(), lag=0.2)

        flows = [
            (0, 1, UP, GREEN, r"\beta_s P_{\ell-1}"),
            (2, 1, UP, GREEN, r"k_\phi(\ell+1)P_{\ell+1}"),
            (1, 0, DOWN, RED, r"k_\phi\ell P_\ell"),
            (1, 2, DOWN, RED, r"\beta_s P_\ell"),
        ]
        for i, j, side, color, flux in flows:
            a, b = (nodes[k].get_center() + side * 0.34 for k in (i, j))
            arrow = Arrow(a, b, buff=0.33, color=color, stroke_width=3)
            label = mt(flux, size=31, color=color).next_to(arrow, side, buff=0.13)
            self.P(GrowArrow(arrow), FadeIn(label), run_time=0.85)
        step = mt(
            r"P_\ell(t+\Delta t)-P_\ell(t)=\Delta t\,"
            r"\big[\beta_sP_{\ell-1}+k_\phi(\ell+1)P_{\ell+1}-(\beta_s+k_\phi\ell)P_\ell\big]+o(\Delta t)",
            size=32,
        ).move_to(DOWN * 0.55)
        self.show(step)
        master = MathTex(
            r"\frac{dP_\ell}{dt}=", r"\beta_sP_{\ell-1}+k_\phi(\ell+1)P_{\ell+1}",
            r"-(\beta_s+k_\phi\ell)P_\ell", font_size=39,
        ).move_to(DOWN * 0.55)
        master[1].set_color(GREEN)
        master[2].set_color(RED)
        self.P(FadeOut(step), FadeIn(master), run_time=0.85)
        self.P(Create(SurroundingRectangle(master, color=GOLD, buff=0.18, stroke_width=2)))
        self.show(mt(r"\dot P_0=k_\phi P_1-\beta_sP_0", 30).move_to(DOWN * 1.67))
        self.show(mt(
            r"J_{\ell+\frac12}=\beta_sP_\ell-k_\phi(\ell+1)P_{\ell+1},\qquad"
            r"\dot P_\ell=J_{\ell-\frac12}-J_{\ell+\frac12}",
            31,
        ).move_to(DOWN * 2.45))
        conservation = self.caption("Each edge current cancels in the sum over all states.")
        self.show(conservation)

        if show_steady:
            steady = self.caption(
                "Balanced copy-number flux can coexist with energy-consuming synthesis."
            )
            self.P(FadeOut(conservation), FadeIn(steady), run_time=0.8)

    def seg_07d(self):
        self.show(self.hdr("7", "Continuum limit and summary"), run_time=0.6)

        expansion = VGroup(
            mt(r"F_\pm(x)=a_\pm(x)p(x,t)", 42, BLUE),
            mt(r"\partial_t p=F_+(x-\delta)+F_-(x+\delta)-F_+(x)-F_-(x)", 37),
            mt(r"F_\pm(x\mp\delta)\simeq F_\pm(x)\mp\delta\partial_xF_\pm"
               r"+\frac{\delta^2}{2}\partial_x^2F_\pm", 39, GOLD),
        ).arrange(DOWN, buff=0.62)
        for line in expansion:
            self.show(line)
        self.W(4.5)
        self.P(FadeOut(expansion), run_time=0.65)

        fp = mt(
            r"\partial_t p=-\partial_x\!\left(Ap\right)+\frac{1}{2}\partial_x^2\!\left(Bp\right)",
            size=42,
            color=GOLD,
        ).move_to(UP * 2.35)
        self.show(fp, run_time=1.2)

        ab = VGroup(
            mt(r"A=\delta\left(a_+-a_-\right)", size=32, color=BLUE),
            Text("drift", font_size=20, color=MUTED),
        ).arrange(DOWN, buff=0.12)
        bb = VGroup(
            mt(r"B=\delta^2\left(a_++a_-\right)", size=32, color=TEAL),
            Text("variance rate", font_size=20, color=MUTED),
        ).arrange(DOWN, buff=0.12)
        VGroup(ab, bb).arrange(RIGHT, buff=1.4).move_to(UP * 1.0)
        self.show(ab, bb, run_time=1.2)

        note = Text(
            "unbiased walk: A = 0 and B = L²β = 2D, so this is the diffusion equation",
            font_size=23,
            color=MUTED,
        ).move_to(UP * 0.1)
        self.show(note, run_time=0.9)

        checks = VGroup(
            Text("exponential  ↔  Poisson: one rate, two laws", font_size=22, color=INK),
            Text("retention multiplies a rate; superposition adds rates; sequence convolves", font_size=22, color=INK),
            Text("maximum entropy needs the support, the measure, and the constraints", font_size=22, color=INK),
            Text("pick the state first; then write propensities, mean, master equation", font_size=22, color=INK),
            Text("incoming master-equation rates carry the departure state's ℓ", font_size=22, color=INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to(DOWN * 1.55)
        self.show(checks, run_time=1.8, lag=0.15)

        tail = Text(
            "Erez, course notes §7–8  ·  Yildiz et al., Science 300, 2061 (2003)  ·  Gillespie, JCP 22, 403 (1976)",
            font_size=18,
            color=MUTED,
        ).move_to(DOWN * 3.45)
        self.show(tail, run_time=0.8)
        self.W(2.0)



class StochasticKineticsKeyframe(StochasticKinetics):
    """The copy-number probability balance, shown after the derivation."""

    def construct(self):
        self.camera.background_color = BG
        self.pad = 0
        self.seg_07c(show_steady=False)
        self.W(2)
