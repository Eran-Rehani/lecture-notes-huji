"""77972 Lecture 0, 13 October 2026 -- Introduction.

Narrated full-lecture explainer in six sections (14 beats). Beat boundaries
were measured from the synthesised narration (see build_lec00_audio.py).
Render with

    manim -qh --fps 30 --media_dir media Lec00_Introduction.py Lec00Introduction

Notation follows Lecture_Summaries/Lec00_Introduction.tex.
"""

import json
from pathlib import Path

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

_TIMING = json.loads((Path(__file__).with_name("lec00_timing.json")).read_text())
TOTAL_FRAMES = _TIMING.pop("_total")
TIMING = [(beat, seg["start"], seg["end"], seg["chapter"], seg["heading"])
          for beat, seg in _TIMING.items()]


def label(content, size=31, color=INK):
    return Text(content, font="DejaVu Sans", font_size=size, color=color)


def math(content, size=44, color=INK):
    return MathTex(content, font_size=size, color=color)


def at(mob, x, y):
    return mob.move_to(x * RIGHT + y * UP)


def tile(content, x, y, width=3.2, color=BLUE):
    words = label(content, 26)
    if words.width > width - 0.38:
        words.scale_to_fit_width(width - 0.38)
    box = RoundedRectangle(width=width, height=0.87, corner_radius=0.15,
                           color=color, stroke_width=2, fill_color=color, fill_opacity=0.1)
    return at(VGroup(box, words), x, y)


def connector(first, second, color=MUTED):
    unit = normalize(second.get_center() - first.get_center())
    return Arrow(first[0].get_boundary_point(unit), second[0].get_boundary_point(-unit),
                 buff=0.08, color=color, stroke_width=3, max_tip_length_to_length_ratio=0.22)


class StrictSyncScene(Scene):
    """Pace every beat by the measured narration boundaries on the 30 fps clock."""

    @property
    def frame(self):
        return round(self.renderer.time * 30)

    def hold_until(self, frame):
        remaining = frame - self.frame
        assert remaining >= 0, (self.frame, frame)
        if remaining:
            self.wait(remaining / 30 + 1e-7, frozen_frame=True)

    def cue(self, fraction, *animations, frames=30):
        self.hold_until(self.start + round(fraction * (self.end - self.start)))
        self.play(*animations, run_time=frames / 30 - 1e-7)

    def construct(self):
        assert config.frame_rate == 30
        self.camera.background_color = BG
        for beat, start, end, chapter, heading in TIMING:
            self.start, self.end = start, end
            assert self.frame == start, (beat, self.frame, start)
            page = VGroup(
                label(chapter, 20, TEAL).to_corner(UL, buff=0.52),
                label(heading, 40).to_edge(UP, buff=0.91),
                Line(6.57 * LEFT, 6.57 * RIGHT, color=MUTED, stroke_width=1)
                .set_y(2.47).set_opacity(0.4),
                label("77972   /   13 October 2026", 18, MUTED).to_corner(DR, buff=0.52),
            )
            transition = [FadeIn(page)]
            if self.mobjects:
                transition.append(FadeOut(Group(*self.mobjects)))
            self.cue(0, *transition, frames=16)
            getattr(self, f"beat_{beat}")()
            self.hold_until(end)
            assert self.frame == end, (beat, self.frame, end)
            print(f"[SYNC] {beat} {start} {end}", flush=True)
        self.hold_until(TOTAL_FRAMES)

    def show(self, fraction, *mobjects):
        self.cue(fraction, LaggedStartMap(FadeIn, VGroup(*mobjects), lag_ratio=0.12))

    def equation(self, fraction, tex, y, color=INK, size=44, x=0):
        equation = at(math(tex, size, color), x, y)
        assert equation.width < 13.0, (tex, equation.width)
        self.cue(fraction, Write(equation), frames=33)
        return equation

    def note(self, fraction, content, y=-2.82, color=GOLD, x=0):
        note = at(label(content, 25, color), x, y)
        assert note.width < 13.0, (content, note.width)
        self.show(fraction, note)

    def reservoir(self, x, flux=1):
        walls = VMobject(color=INK, stroke_width=3).set_points_as_corners(
            [1.02 * LEFT + UP, 1.02 * LEFT - UP, 1.02 * RIGHT - UP, 1.02 * RIGHT + UP]
        )
        water = Rectangle(width=2, height=1.17, stroke_width=0,
                          fill_color=BLUE, fill_opacity=0.31).set_y(-0.4)
        surface = Line(LEFT, RIGHT, color=TEAL, stroke_width=3).set_y(0.185)
        inlet = Arrow(2.45 * LEFT + 0.42 * UP, 1.06 * LEFT + 0.42 * UP, buff=0,
                      color=BLUE, stroke_width=3 * flux)
        outlet = Arrow(1.02 * RIGHT - 0.65 * UP, 2.42 * RIGHT - 0.65 * UP, buff=0,
                       color=GOLD, stroke_width=3 * flux)
        return VGroup(water, walls, surface, inlet, outlet).shift(x * RIGHT)

    # ---------------------------------------------------------------- section 1
    def beat_11(self):
        self.show(0.10, at(label("Lecture 0 -- Introduction", 44), 0, 1.55),
                    at(label("77972  Physical Models of Biological Systems", 26, MUTED), 0, 0.62),
                    at(label("13 October 2026", 20, TEAL), 0, -0.25))
        self.note(0.60, "Why model living systems at all?")

    def beat_12(self):
        electron = tile("An electron: charge, mass, spin", -4.55, 0.75, 5.9, VIOLET)
        cell = tile("A cell: thousands of interacting parts", 4.55, 0.75, 5.9, BLUE)
        self.show(0.10, electron, cell)
        self.cue(0.42, GrowArrow(connector(electron, cell, GOLD)), frames=40)
        self.note(0.72, "We cannot write down every force and solve.")

    def beat_13(self):
        co2 = tile("Carbon dioxide in", -4.7, 0.8, 3.6, GOLD)
        life = tile("Photosynthetic life", 0, 0.8, 4.0, GREEN)
        o2 = tile("Oxygen out", 4.75, 0.8, 3.1, BLUE)
        self.show(0.10, co2, life, o2)
        self.cue(0.42, GrowArrow(connector(co2, life, GOLD)),
                 GrowArrow(connector(life, o2, TEAL)), frames=44)
        feedback = CurvedArrow([5.1, 0.2, 0], [-0.1, 0.2, 0], angle=-PI / 3, color=GOLD)
        self.cue(0.70, Create(feedback),
                 FadeIn(at(label("Life changes the conditions for life", 25, GOLD), 1.6, -1.15)))

    def beat_14(self):
        boundary = Ellipse(width=3.6, height=2.6, color=TEAL, stroke_width=3)
        cell = VGroup(boundary, Circle(radius=0.38, color=VIOLET, fill_opacity=0.16).shift(0.6 * LEFT),
                      at(label("Cell", 29), 0, 0.52))
        inputs = VGroup(*(Arrow([-4.9, y, 0], [-1.35, y, 0], color=BLUE, buff=0.15)
                          for y in (0.5, -0.5)))
        outputs = VGroup(*(Arrow([1.35, y, 0], [4.9, y, 0], color=GOLD, buff=0.15)
                           for y in (0.5, -0.5)))
        self.show(0.10, cell)
        self.show(0.30, inputs, outputs,
                  at(label("Matter, free energy in", 24, BLUE), -3.3, 1.05),
                  at(label("Heat, waste out", 24, GOLD), 3.3, 1.05))
        self.note(0.68, "A steady cell exports the entropy it generates.")

    # ---------------------------------------------------------------- section 2
    def beat_21(self):
        self.show(0.08, self.reservoir(0),
                  at(label("One waterline", 31, TEAL), 0, 1.55))
        paths = [Line(2.35 * LEFT + 0.42 * UP, 0.75 * LEFT + 0.13 * UP),
                 Line(0.75 * RIGHT - 0.65 * UP, 2.33 * RIGHT - 0.65 * UP)]
        dots = [Dot(path.get_start(), color=color, radius=0.09)
                for path, color in zip(paths, [BLUE, GOLD])]
        self.cue(0.26, *(MoveAlongPath(dot, path) for dot, path in zip(dots, paths)), frames=50)
        self.note(0.58, "A constant level is a balance, not stillness.")

    def beat_22(self):
        self.equation(0.12, r"\Delta W \simeq (Q_{\rm in}-Q_{\rm out})\,\Delta t", -0.95, size=38)
        self.equation(0.44, r"\dot W=Q_{\rm in}-Q_{\rm out}", -1.85, TEAL)
        self.equation(0.70, r"\dot W=0\quad\Longrightarrow\quad Q_{\rm in}=Q_{\rm out}",
                      -2.78, GOLD, 40)

    def beat_23(self):
        self.show(0.10, self.reservoir(-3.4), self.reservoir(3.4, 3),
                  at(label("Same observation", 30, TEAL), 0, 1.85))
        self.show(0.48, at(label("Small fluxes", 27, BLUE), -3.4, -1.7),
                  at(label("Large fluxes", 27, GOLD), 3.4, -1.7))
        self.note(0.78, "The level constrains the ratio, not the size, of the flows.")

    # ---------------------------------------------------------------- section 3
    def beat_31(self):
        parts = {name: tile(name, x, 0.7, 2.9, color)
                 for name, x, color in zip(("Variables", "Processes", "Relations"),
                                           (-4.6, 0, 4.6), (VIOLET, BLUE, TEAL))}
        nodes = list(parts.values())
        self.show(0.10, *nodes)
        self.cue(0.34, LaggedStart(*(GrowArrow(connector(left, right))
                                    for left, right in zip(nodes, nodes[1:])), lag_ratio=0.25))
        self.note(0.66, "Commit to assumptions that could be wrong.")

    def beat_32(self):
        self.equation(0.14, r"(5-7)\,\mathrm{units/min}=-2\,\mathrm{units/min}", -1.5)
        self.note(0.52, "The equation is the verbal story, made precise.")

    # ---------------------------------------------------------------- section 4
    def beat_41(self):
        a = tile("Level rises", -4.3, 0.5)
        b = tile("Drain speeds up", 0, 0.5, 3.6, GOLD)
        c = tile("Excess shrinks", 4.3, 0.5, 3.5, TEAL)
        self.show(0.10, at(label("Prediction: disturb and watch return", 26), 0, 1.62))
        self.cue(0.44, LaggedStartMap(FadeIn, VGroup(a, b, c), lag_ratio=0.16),
                 GrowArrow(connector(a, b)), GrowArrow(connector(b, c)), frames=46)
        self.note(0.76, "A testable consequence follows from the assumptions.")

    def beat_42(self):
        self.note(0.20, "Intuition: anticipate the response to a change never tried.", y=-2.6)

    def beat_43(self):
        self.show(0.10, self.reservoir(-3.45), self.reservoir(3.45, 3),
                  at(label("Two tanks, one level", 30, TEAL), 0, 1.85))
        self.show(0.46, at(label("Small fluxes", 27, BLUE), -3.45, -1.7),
                  at(label("Large fluxes", 27, GOLD), 3.45, -1.7))
        self.note(0.76, "Perturb the system and measure how fast it returns.")

    # ---------------------------------------------------------------- section 5
    def beat_51(self):
        scale = {name: tile(name, x, 0.7, 2.05, color)
                 for name, x, color in zip(("Molecule", "Cell", "Population",
                                            "Community", "Ecosystem"),
                                           (-5.1, -2.55, 0, 2.55, 5.1),
                                           (VIOLET, BLUE, TEAL, GREEN, GOLD))}
        nodes = list(scale.values())
        self.show(0.10, *nodes)
        self.cue(0.28, LaggedStart(*(GrowArrow(connector(left, right))
                                    for left, right in zip(nodes, nodes[1:])), lag_ratio=0.14))
        self.show(0.44, at(label("Binding shape?", 25, VIOLET), -5.1, -0.65),
                  at(label("Total count?", 25, TEAL), 0, -0.65),
                  at(label("Species interactions?", 25, GREEN), 4.5, -0.65))
        self.note(0.80, "Keep the mechanism that controls the observable.")

    def beat_52(self):
        rows = [
            (-4.35, "Space", "Well mixed or gradients?", BLUE),
            (0, "Fluctuations", "Mean or distribution?", VIOLET),
            (4.35, "Discreteness", "Individuals or density?", TEAL),
        ]
        for fraction, (x, name, question, color) in zip((0.12, 0.26, 0.40), rows):
            self.show(fraction, tile(name, x, 0.7, 3.5, color), at(label(question, 24), x, -0.55))
        self.note(0.70, "Extinction is a fluctuation; a mean cannot fluctuate.")

    def beat_53(self):
        axes, names = self.graph(3, 1.1, "Time (years)", "Relative search interest")
        curve = axes.plot(lambda t: 0.51 - 0.34 * np.cos(TAU * t), x_range=[0, 3, 0.025], color=TEAL)
        names[0].shift(0.28 * DOWN)
        self.show(0.10, axes, names, at(label("Schematic", 19, GOLD), 4.95, 1.85))
        self.cue(0.24, Create(curve), frames=62)
        ticks = [math(str(t), 23).next_to(axes.c2p(t, 0), DOWN, buff=0.12) for t in range(4)]
        self.show(0.44, *ticks)
        self.note(0.68, "Correlation forecasts; it does not explain.", y=-3.05)

    # ---------------------------------------------------------------- section 6
    def beat_61(self):
        nodes = [tile(name, x, 0.56, 2.75, color) for name, x, color in
                 zip(("Formulate", "Solve", "Compare with data", "Revise"),
                     (-4.85, -1.7, 1.62, 4.95), (BLUE, VIOLET, TEAL, GOLD))]
        self.show(0.10, *nodes)
        self.cue(0.24, LaggedStart(*(GrowArrow(connector(a, b))
                                    for a, b in zip(nodes, nodes[1:])), lag_ratio=0.22))
        back = CurvedArrow([5.0, 0.05, 0], [-4.85, 0.05, 0], angle=-PI / 4, color=GOLD)
        self.cue(0.56, Create(back), frames=44)
        self.note(0.78, "When comparison fails, ask which assumption failed.")

    def beat_62(self):
        lines = [
            "Living systems are open, and they edit their environment.",
            "A model is variables, processes, and relations.",
            "Steady does not mean static: balance can hide rapid replacement.",
            "Choose the scale; perturb and measure; formulate, solve, compare, revise.",
        ]
        self.show(0.10, *[at(label(line, 28), 0, 1.35 - 0.78 * i) for i, line in enumerate(lines)])
        self.note(0.62, "Further reading: Erez course notes Ch. 0; Nelson, Ch. 2.", y=-2.6)

    def graph(self, x_max, y_max, x_label, y_label, *, x=0, width=9, height=3.5):
        axes = Axes(
            x_range=[0, x_max, x_max / 4], y_range=[0, y_max, y_max / 4],
            x_length=width, y_length=height, tips=False,
            axis_config={"color": MUTED, "stroke_width": 2, "include_ticks": False},
        )
        at(axes, x, -0.23)
        labels = VGroup(
            label(x_label, 20, MUTED).next_to(axes.x_axis, DOWN, buff=0.23),
            label(y_label, 20, MUTED).rotate(PI / 2).next_to(axes.y_axis, LEFT, buff=0.28),
        )
        return axes, labels
