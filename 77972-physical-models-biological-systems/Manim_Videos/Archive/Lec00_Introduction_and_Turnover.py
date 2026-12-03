"""77972 Lecture 1, 13 October 2026.

Render IntroductionAndTurnover at 30 fps. Frame boundaries were measured
from the Kokoro narration. Mux the silent render with the narration track.
Notation follows Lec00_Introduction and Lec01_Modelling_and_HIV_Dynamics.
"""
from math import exp, log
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
    """Use the render clock and assert every measured boundary."""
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
        for chapter, start, end, beat, heading in TIMING:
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
            assert self.frame == end
            print(f"[SYNC] {beat} {start} {end}", flush=True)
        self.hold_until(self.frame + 60)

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

    def beat_11(self):
        self.show(0.08, self.reservoir(0), at(label("One waterline", 31, TEAL), 0, 1.55))
        paths = [Line(2.35 * LEFT + 0.42 * UP, 0.75 * LEFT + 0.13 * UP),
                 Line(0.75 * RIGHT - 0.65 * UP, 2.33 * RIGHT - 0.65 * UP)]
        dots = [Dot(path.get_start(), color=color, radius=0.09)
                for path, color in zip(paths, [BLUE, GOLD])]
        self.cue(0.24, *(MoveAlongPath(dot, path) for dot, path in zip(dots, paths)), frames=50)
        self.note(0.5, "What can a constant level tell us about what flows through it?")

    def beat_12(self):
        nodes = {
            "light": tile("Sunlight", -4.2, 0.65, 2.65, GOLD),
            "life": tile("Photosynthetic life", 0, 0.65, 3.45, GREEN),
            "air": tile("Atmospheric oxygen", 4.15, 0.65, 3.35, BLUE),
        }
        self.show(0.18, nodes["light"], nodes["life"])
        self.cue(0.48, GrowArrow(connector(nodes["light"], nodes["life"], GOLD)), FadeIn(nodes["air"]))
        self.cue(0.57, GrowArrow(connector(nodes["life"], nodes["air"], TEAL)))
        feedback = CurvedArrow([4.1, 0.15, 0], [0, 0.13, 0], angle=-PI / 3, color=GOLD)
        self.cue(0.75, Create(feedback), FadeIn(at(label("Changes the conditions for life", 26, GOLD), 2, -1.15)))

    def beat_13(self):
        boundary = Ellipse(width=3.5, height=2.55, color=TEAL, stroke_width=3)
        cell = VGroup(boundary, Circle(radius=0.36, color=VIOLET, fill_opacity=0.16).shift(0.58 * LEFT),
                      at(label("Cell", 29), 0, 0.49))
        inputs = VGroup(*(Arrow([-4.7, y, 0], [-1.27, y, 0], color=BLUE, buff=0.15)
                          for y in (0.48, -0.48)))
        outputs = VGroup(*(Arrow([1.27, y, 0], [4.7, y, 0], color=GOLD, buff=0.15)
                           for y in (0.48, -0.48)))
        self.show(0.08, cell)
        self.show(0.24, inputs, outputs, at(label("Free energy", 26, BLUE), -3.2, 0.91),
                  at(label("Matter", 26, BLUE), -3.2, -0.91), at(label("Heat", 26, GOLD), 3.2, 0.91),
                  at(label("Waste", 26, GOLD), 3.2, -0.91))
        self.note(0.66, "A steady cell can produce entropy and export it.")

    def beat_21(self):
        self.show(0.09, tile("Variables", -4.3, 0.75, 3.0), tile("Processes", 0, 0.75, 3.0),
                  tile("Relationships", 4.3, 0.75, 3.0))
        self.show(0.39, tile("Observation: flat level", -4.3, -1.1, 3.7, TEAL),
                  tile("Assumption: two flows", 0, -1.1, 3.9, VIOLET),
                  tile("Prediction: response", 4.3, -1.1, 3.7, GOLD))
        self.note(0.78, "A testable consequence follows from the assumptions.")

    def beat_22(self):
        self.show(0.13, self.reservoir(0, 2), at(label("5 units/min", 27, BLUE), -2.85, 0.87),
                  at(label("7 units/min", 27, GOLD), 2.85, -1.14))
        self.equation(0.42, r"(5-7)\,\mathrm{units/min}=-2\,\mathrm{units/min}", -2.05)
        self.note(0.7, "The amount is falling.")

    def beat_23(self):
        a = tile("Level rises", -4.2, 0.45)
        b = tile("Drain speeds up", 0, 0.45, 3.55, GOLD)
        c = tile("Excess shrinks", 4.2, 0.45, 3.45, TEAL)
        self.show(0.13, at(label("Prediction: test a new condition", 27), 0, 1.67))
        self.cue(0.48, LaggedStartMap(FadeIn, VGroup(a, b, c), lag_ratio=0.16),
                 GrowArrow(connector(a, b)), GrowArrow(connector(b, c)))
        self.note(0.76, "Intuition: the drain counteracts a rise in level.")

    def beat_24(self):
        self.show(0.13, self.reservoir(-3.35), self.reservoir(3.35, 3),
                  at(label("Same observation", 30, TEAL), 0, 1.79))
        self.show(0.46, at(label("Small fluxes", 27, BLUE), -3.35, -1.75),
                  at(label("Large fluxes", 27, GOLD), 3.35, -1.75))
        self.note(0.73, "Change the input and measure the response.")

    def beat_31(self):
        scale = {name: tile(name, x, 0.7, 2.03, color)
                 for name, x, color in zip(("Molecule", "Cell", "Population", "Community", "Ecosystem"),
                                           (-5.05, -2.52, 0, 2.52, 5.05),
                                           (VIOLET, BLUE, TEAL, GREEN, GOLD))}
        nodes = list(scale.values())
        self.show(0.09, *nodes)
        self.cue(0.25, LaggedStart(*(GrowArrow(connector(left, right))
                                    for left, right in zip(nodes, nodes[1:])), lag_ratio=0.13))
        self.show(0.4, at(label("Binding shape?", 25, VIOLET), -5.05, -0.65),
                  at(label("Total count?", 25, TEAL), 0, -0.65),
                  at(label("Species interactions?", 25, GREEN), 4.33, -0.65))
        self.note(0.78, "Keep the mechanism that controls the observable.")

    def beat_32(self):
        rows = [
            (-4.25, "Space", "Well mixed or gradients?", BLUE),
            (0, "Fluctuations", "Mean or distribution?", VIOLET),
            (4.25, "Discreteness", "Individuals or density?", TEAL),
        ]
        for fraction, (x, name, question, color) in zip((0.12, 0.25, 0.37), rows):
            self.show(fraction, tile(name, x, 0.7, 3.4, color), at(label(question, 24), x, -0.52))
        self.note(0.71, "At small counts, extinction can matter even when the mean grows.")

    def beat_33(self):
        axes, names = self.graph(3, 1.1, "Time (years)", "Relative search interest")
        curve = axes.plot(lambda t: 0.51 - 0.34 * np.cos(TAU * t), x_range=[0, 3, 0.025], color=TEAL)
        names[0].shift(0.28 * DOWN)
        self.show(0.11, axes, names, at(label("Schematic", 19, GOLD), 4.87, 1.83))
        self.cue(0.22, Create(curve), frames=65)
        ticks = [math(str(t), 23).next_to(axes.c2p(t, 0), DOWN, buff=0.12) for t in range(4)]
        self.show(0.4, *ticks)
        self.note(0.65, "A seasonal forecast leaves the cause open.", y=-3.05)

    def beat_34(self):
        nodes = [tile(name, x, 0.56, 2.77, color) for name, x, color in
                 zip(("Formulate", "Solve", "Compare with data", "Revise"),
                     (-4.75, -1.6, 1.62, 4.87), (BLUE, VIOLET, TEAL, GOLD))]
        self.show(0.09, *nodes)
        self.cue(0.22, LaggedStart(*(GrowArrow(connector(a, b)) for a, b in zip(nodes, nodes[1:])), lag_ratio=0.2))
        back = CurvedArrow([4.85, 0.05, 0], [-4.75, 0.05, 0], angle=-PI / 4, color=GOLD)
        self.cue(0.54, Create(back), frames=43)
        self.note(0.76, "Compare competing models where their predictions differ.")

    def beat_41(self):
        self.show(0.08, self.reservoir(-3.25).shift(0.55 * UP),
                  self.reservoir(3.25, 3).shift(0.55 * UP))
        self.equation(0.26, r"\Delta W \simeq (Q_{\rm in}-Q_{\rm out})\,\Delta t", -0.98, size=38)
        self.equation(0.51, r"\dot W=Q_{\rm in}-Q_{\rm out}", -1.83, TEAL)
        self.equation(0.70, r"\dot W=0\quad\Longrightarrow\quad Q_{\rm in}=Q_{\rm out}", -2.76, GOLD, 40)

    def beat_42(self):
        tank = self.reservoir(-3.75).shift(0.48 * UP)
        brace = BraceBetweenPoints([-4.78, -0.52, 0], [-4.78, 0.665, 0], direction=LEFT)
        self.show(0.08, tank, brace, math("h").next_to(brace, LEFT, buff=0.10))
        self.equation(0.16, r"p_{\rm bottom}A=p_{\rm top}A+\rho Ahg", 1.52, size=35, x=2.52)
        self.equation(0.32, r"\Delta p=\rho gh", 0.60, TEAL, 40, 2.52)
        self.equation(0.49, r"Q_{\rm out}=G\Delta p=G\rho gh", -0.38, size=36, x=2.52)
        self.equation(0.67, r"W=Ah\quad\Rightarrow\quad Q_{\rm out}=\kappa W", -1.4, GOLD, 35, 2.4)
        self.equation(0.80, r"\kappa=G\rho g/A\quad[\mathrm{time}^{-1}]", -2.46, TEAL, 34, 2.4)

    def beat_43(self):
        self.equation(0.09, r"\dot W=Q_{\rm in}-\kappa W,\qquad W^*=\frac{Q_{\rm in}}{\kappa}", 1.41)
        self.equation(0.30, r"u=W-W^*\qquad\Longrightarrow\qquad\dot u=-\kappa u", 0.43, TEAL)
        self.equation(0.51, r"\frac{du}{u}=-\kappa\,dt\qquad\Longrightarrow\qquad"
                           r"\ln\left|\frac{u(t)}{u(0)}\right|=-\kappa t", -0.63, size=41)
        result = self.equation(0.73, r"W(t)=W^*+[W(0)-W^*]e^{-\kappa t}", -1.98, GOLD, 47)
        self.cue(0.84, Create(SurroundingRectangle(result, color=GOLD, buff=0.2, stroke_width=2)))

    def beat_44(self):
        axes, names = self.graph(4, 1.65, "Time in units of 1/κ", "Volume in units of W*")
        steady = DashedLine(axes.c2p(0, 1), axes.c2p(4, 1), color=GOLD)
        plots = [axes.plot(lambda t: 1 + deviation * exp(-t), x_range=[0, 4], color=color)
                 for deviation, color in ((0.57, BLUE), (-0.57, TEAL))]
        self.show(0.07, axes, names, steady)
        self.cue(0.17, *(Create(plot) for plot in plots), frames=56)
        t_line = DashedLine(axes.c2p(1, 0), axes.c2p(1, 1.52), color=MUTED)
        self.cue(0.36, Create(t_line), FadeIn(Dot(axes.c2p(1, 1 + 0.57 / exp(1)), color=BLUE)),
                 FadeIn(Dot(axes.c2p(1, 1 - 0.57 / exp(1)), color=TEAL)))
        self.show(0.43, math("1", 24).next_to(axes.c2p(1, 0), DOWN, buff=0.12),
                  math("1", 24, GOLD).next_to(axes.c2p(0, 1), LEFT, buff=0.14))
        self.equation(0.56, r"Q_{\rm in}=2\,\mathrm{mL/min},\quad W^*=20\,\mathrm{mL},"
                           r"\quad \tau=1/\kappa=10\,\mathrm{min}", -2.79, GOLD, 32)

    def beat_51(self):
        axes, names = self.graph(10, 1.1, "Time (schematic)", "Viral load (relative)")
        profile = [axes.c2p(x, y) for x, y in [(0, .04), (.6, .29), (1.2, .98), (1.8, .44),
                    (2.5, .29), (4, .28), (6, .29), (7.5, .31), (8.75, .47), (10, .83)]]
        self.show(0.08, axes, names)
        self.cue(0.18, Create(VMobject(color=TEAL, stroke_width=4).set_points_smoothly(profile)), frames=66)
        brace = BraceBetweenPoints(axes.c2p(2.5, 0.29), axes.c2p(7.5, 0.29), direction=UP, color=GOLD)
        self.cue(0.37, GrowFromCenter(brace), FadeIn(label("Approximate plateau", 22, GOLD).next_to(brace, UP)))
        self.note(0.68, "After intervention: roughly 100-fold less measured RNA in 7–10 days.")

    def beat_52(self):
        dna, rna, protein = (tile("DNA", -4.1, 0.9), tile("Messenger RNA", 0, 0.9, 3.2, TEAL),
                             tile("Protein", 4.1, 0.9, 3.1, VIOLET))
        self.show(0.08, dna, rna, protein)
        self.cue(0.20, GrowArrow(connector(dna, rna)), GrowArrow(connector(rna, protein)))
        reverse_rna = tile("HIV RNA", 0, -0.56, 2.75, GOLD)
        reverse_dna = tile("Viral DNA", -4.1, -0.56, 2.75, VIOLET)
        self.cue(0.35, FadeIn(reverse_rna), FadeIn(reverse_dna), GrowArrow(connector(reverse_rna, reverse_dna, GOLD)))
        self.show(0.42, at(label("Reverse transcription", 21, GOLD), -2.05, -1.25))
        self.show(0.58, tile("Protease supports maturation", 1.9, -1.84, 6.25, VIOLET))
        self.note(0.78, "After inhibition, RNA-containing particles can still be released.")

    def beat_53(self):
        self.show(0.08, tile("RNA copies per millilitre", -3.7, 1.13, 4.8, TEAL),
                  tile("Particles in a compartment", 3.7, 1.13, 5.0, BLUE))
        self.equation(0.30, r"\text{concentration}\ \times\ \text{effective volume}\ \propto\ N_V", -0.22, size=40)
        self.show(0.55, tile("Production", -3.7, -1.55, 3.8, BLUE),
                  at(math("=", 45, GOLD), 0, -1.55), tile("Clearance", 3.7, -1.55, 3.8, GOLD))
        self.note(0.76, "The source persists because infected cells are still present.")

    def beat_54(self):
        axes, names = self.graph(7, 1.12, "Time after treatment (schematic)", "Relative abundance")
        decline = axes.plot(lambda t: exp(-0.75*t), x_range=[0, 7], color=TEAL)
        rebound = axes.plot(lambda t: 0.022 * exp(0.55*t), x_range=[0, 7], color=GOLD)
        self.show(0.07, axes, names)
        self.cue(0.19, Create(decline), Create(rebound), frames=61)
        self.show(0.38, at(label("Sensitive lineage", 23, TEAL), -2.58, 0.87),
                  at(label("Resistant lineage", 23, GOLD), 2.57, 0.72))
        self.equation(0.60, r"P(A\cap B)=P(A)P(B)\quad\text{if independent}", -2.79, GOLD, 34)

    def beat_61(self):
        cells = tile("Infected cells", -3.55, 0.15, 3.8, TEAL)
        particles = tile("Free particles", 3.55, 0.15, 3.8, BLUE)
        self.show(0.08, cells, particles, at(math("N_I", 43, TEAL), -3.55, 0.95),
                  at(math("N_V", 43, BLUE), 3.55, 0.95))
        self.cue(0.28, GrowArrow(connector(cells, particles, GREEN)),
                 FadeIn(at(math(r"\gamma N_I", 38, GREEN), 0, 0.57)))
        arrows = [Arrow([x, -0.29, 0], [x, -1.73, 0], buff=0.11, color=GOLD)
                  for x in [-3.55, 3.55]]
        self.cue(0.47, *(GrowArrow(arrow) for arrow in arrows),
                 FadeIn(at(math(r"k_I N_I", 36, GOLD), -2.58, -1.04)),
                 FadeIn(at(math(r"k_V N_V", 36, GOLD), 4.5, -1.04)))
        feedback = CurvedArrow([3.55, 1.29, 0], [-3.55, 1.29, 0], angle=PI / 4, color=RED)
        self.cue(0.69, Create(feedback), FadeIn(at(label("New infections blocked", 24, RED), 0, 2.19)))
        self.cue(0.79, Create(Cross(Dot([0, 1.99, 0], radius=0.15), stroke_color=RED, stroke_width=5)))

    def beat_62(self):
        self.equation(0.08, r"\dot N_I=-k_I N_I\quad\Longrightarrow\quad N_I(t)=N_{I0}e^{-k_I t}", 1.35, TEAL)
        self.equation(0.30, r"\beta=\gamma N_{I0}=k_VN_{V0}", 0.22, GOLD)
        self.equation(0.52, r"\dot N_V=\underbrace{\beta e^{-k_I t}}_{\text{production}}"
                           r"-\underbrace{k_VN_V}_{\text{clearance}}", -1.1)
        self.equation(0.77, r"\dot N_V(0)=\beta-k_VN_{V0}=0", -2.66, GOLD, 40)

    def beat_63(self):
        self.equation(0.08, r"\dot N_V+k_V N_V=\beta e^{-k_I t}", 1.40, size=45)
        self.equation(0.28, r"\frac{d}{dt}(\mu N_V)=\mu\dot N_V+\dot\mu N_V", 0.40, TEAL)
        self.equation(0.52, r"\dot\mu=k_V\mu\quad\Longrightarrow\quad\mu=e^{k_Vt}", -0.73, GOLD)
        self.equation(0.76, r"\frac{d}{dt}(e^{k_Vt}N_V)=\beta e^{(k_V-k_I)t}", -2.15, TEAL, 47)

    def beat_64(self):
        self.equation(0.08, r"e^{k_Vt}N_V(t)-N_{V0}=\beta\int_0^t e^{(k_V-k_I)s}\,ds", 1.50, size=42)
        self.equation(0.29, r"N_V=N_{V0}e^{-k_Vt}+\beta\frac{e^{-k_It}-e^{-k_Vt}}{k_V-k_I}", 0.30, size=40)
        self.equation(0.51, r"\frac{N_V(t)}{N_{V0}}="
                           r"\frac{k_Ve^{-k_It}-k_Ie^{-k_Vt}}{k_V-k_I}"
                           r"\qquad(k_I\ne k_V)", -1.04, GOLD, 43)
        self.equation(0.78, r"N_V(t)=N_{V0}e^{-k_Vt}+\int_0^t \beta e^{-k_Is}\,e^{-k_V(t-s)}\,ds",
                      -2.65, TEAL, 34)

    def beat_65(self):
        self.equation(0.08, r"k_I=k_V=k\quad\Longrightarrow\quad"
                           r"\frac{d}{dt}(e^{kt}N_V)=\beta", 1.39)
        self.equation(0.30, r"e^{kt}N_V-N_{V0}=\beta t", 0.24, TEAL)
        self.equation(0.53, r"\frac{N_V}{N_{V0}}=(1+kt)e^{-kt}", -1.03, GOLD, 48)
        self.equation(0.72, r"\dot N_V(0)=0", -2.46, TEAL)

    def viral_plot(self, logarithmic=False, x=0, width=8.7):
        axes, labels = self.graph(5, 5.6 if logarithmic else 1.15, "Time × slower rate",
                                  "Log normalized load" if logarithmic else "Normalized load",
                                  x=x, width=width, height=3.05)
        load = lambda t: 2 * exp(-t) - exp(-2*t)
        equal = lambda t: (1 + t) * exp(-t)
        transform = (lambda y: 5.3 + log(y)) if logarithmic else (lambda y: y)
        if logarithmic:
            labels[1] = at(math(r"\ln(N_V/N_{V0})", 25).rotate(PI/2), x - width / 2 - 0.64, 0)
            values = (0, -2, -4)
            positions = (5.3, 3.3, 1.3)
        else:
            values = (0, 0.5, 1)
            positions = values
        labels.add(*(math(str(v), 20).next_to(axes.c2p(0, y), LEFT, buff=0.1)
                     for v, y in zip(values, positions)))
        labels.add(*(math(str(v), 19).next_to(axes.c2p(v, 0), DOWN, buff=0.08) for v in (0, 2, 4)))
        labels[0].shift(0.15 * DOWN)
        labels[1].shift(0.14 * LEFT)
        curves = [axes.plot(lambda t: transform(fn(t)), x_range=[0, 5, 0.04], color=color, stroke_width=4)
                  for fn, color in [(load, TEAL), (equal, VIOLET)]]
        return axes, labels, curves

    def beat_71(self):
        axes, names, curves = self.viral_plot(x=-2.6, width=6.02)
        self.show(0.07, axes, names)
        self.cue(0.18, *(Create(curve) for curve in curves), frames=52)
        self.cue(0.30, Create(Line(axes.c2p(0, 1), axes.c2p(1.2, 1), color=GOLD)))
        self.equation(0.36, r"\dot N_V(0)=0", 1.04, GOLD, 41, 3.55)
        self.equation(0.57, r"\frac{\ddot N_V(0)}{N_{V0}}=-k_Ik_V", -0.10, TEAL, 40, 3.55)
        self.equation(0.75, r"\frac{N_V}{N_{V0}}=1-\tfrac12 k_Ik_Vt^2+O(t^3)", -1.35, size=31, x=3.55)
        self.show(0.85, at(math(r"k_V=2k_I", 24, TEAL), -4.36, -2.7),
                  at(math(r"k_V=k_I", 24, VIOLET), -1.2, -2.7))

    def beat_72(self):
        left, left_names, left_curves = self.viral_plot(x=-3.46, width=5.15)
        right, right_names, right_curves = self.viral_plot(True, x=3.70, width=5.15)
        self.show(0.07, left, left_names, right, right_names,
                  at(label("Linear", 24), -3.46, 1.65), at(label("Semilog", 24), 3.70, 1.65))
        self.cue(0.21, Create(left_curves[0]), Create(right_curves[0]), frames=48)
        tail = DashedLine(right.c2p(2.05, 5.3 + log(2) - 2.05),
                          right.c2p(5, 5.3 + log(2) - 5), color=GOLD)
        self.cue(0.38, Create(tail))
        self.equation(0.52, r"\frac{d}{dt}\ln(N_V/N_{V0})\ \longrightarrow\ -\min(k_I,k_V)", -2.83, GOLD, 36)
        self.equation(0.78, r"\tau=1/k,\qquad t_{1/2}=\ln 2/k", -3.46, size=29)

    def beat_73(self):
        self.equation(0.08, r"k_I=1\,\mathrm{day}^{-1},\qquad k_V=2\,\mathrm{day}^{-1}", 1.40, size=43)
        self.equation(0.25, r"N_V/N_{V0}=2e^{-t/T}-e^{-2t/T},\qquad T=1\,\mathrm{day}", 0.39, TEAL, 38)
        self.equation(0.42, r"N_V(T)/N_{V0}=2/e-1/e^2\approx0.600", -0.62, GOLD)
        self.equation(0.60, r"k_I\leftrightarrow k_V\qquad\Longrightarrow\qquad"
                           r"\text{same normalized curve}", -1.72, TEAL, 37)
        self.note(0.79, "A second observable can identify which rate belongs to which population.")

    def beat_74(self):
        axes, names, curves = self.viral_plot(x=-2.65, width=6.0)
        self.show(0.07, axes, names)
        self.cue(0.18, Create(curves[0]))
        dots = VGroup(*(Dot(axes.c2p(t, y), radius=0.052, color=GOLD)
                        for t, y in [(0.08,.99),(.44,.88),(.83,.71),(1.23,.48),
                                     (1.8,.31),(2.55,.173),(3.3,.118),(4.05,.13),(4.75,.22)]))
        self.show(0.28, dots, at(label("Illustrative observations", 20, GOLD), -2.51, -2.53),
                  at(label("Early-decay model", 21, TEAL), -2.05, 1.17))
        self.show(0.36, *(DashedLine(axes.c2p(t, 2*exp(-t)-exp(-2*t)), axes.c2p(t, y),
                                     color=GOLD, dash_length=0.042, stroke_width=2)
                          for t, y in ((4.05, 0.13), (4.75, 0.22))))
        self.equation(0.42, r"r_i=y_{i,\rm obs}-y_{i,\rm pred}", 1.18, size=34, x=3.33)
        self.show(0.53, at(label("Check the shoulder,\ntail, and residuals", 27, TEAL), 3.45, 0.04))
        self.show(0.75, at(label("Revise when residuals\nshow a systematic pattern.", 25, GOLD), 3.45, -1.35))
        self.equation(0.88, r"\text{formulate}\ \to\ \text{solve}\ \to\ \text{compare}\ \to\ \text{revise}", -3.12, TEAL, 34)


class IntroductionAndTurnover(StrictSyncScene):
    """Seven narrated chapters, with the final model-check frame as the keyframe."""


TIMING = [('Why model living systems?', 0, 856, '11', 'A level can hide a flow'),
 ('Why model living systems?', 856, 2007, '12', 'Life changes its surroundings'),
 ('Why model living systems?', 2007, 3252, '13', 'A cell is an open system'),
 ('What mathematical models give us', 3252, 4419, '21', 'From assumptions to consequences'),
 ('What mathematical models give us', 4419, 5410, '22', 'Consistency'),
 ('What mathematical models give us', 5410, 6501, '23', 'Prediction and intuition'),
 ('What mathematical models give us', 6501, 7531, '24', 'Inference'),
 ('Choosing a scale and testing a model', 7531, 8593, '31', 'Choose the level of description'),
 ('Choosing a scale and testing a model', 8593, 9718, '32', 'Space, noise, and individuals'),
 ('Choosing a scale and testing a model', 9718, 10779, '33', 'A pattern can forecast'),
 ('Choosing a scale and testing a model', 10779, 11879, '34', 'The modelling cycle'),
 ('The leaky container', 11879, 13074, '41', 'Conservation and steady state'),
 ('The leaky container', 13074, 14419, '42', 'Why flow depends on the level'),
 ('The leaky container', 14419, 15768, '43', 'Solving for the relaxation'),
 ('The leaky container', 15768, 17059, '44', 'Same level, different timescale'),
 ('A perturbation reveals HIV turnover', 17059, 18322, '51', 'The untreated plateau'),
 ('A perturbation reveals HIV turnover', 18322, 19881, '52', 'What the intervention changes'),
 ('A perturbation reveals HIV turnover', 19881, 21106, '53', 'What the assay counts'),
 ('A perturbation reveals HIV turnover', 21106, 22410, '54', 'Selection and rebound'),
 ('Build and solve the two-population model', 22410, 23549, '61', 'Two populations, three flows'),
 ('Build and solve the two-population model', 23549, 24712, '62', 'The source runs down'),
 ('Build and solve the two-population model', 24712, 25883, '63', 'Make the left side a product'),
 ('Build and solve the two-population model',
  25883,
  26993,
  '64',
  'Integrate and apply the initial condition'),
 ('Build and solve the two-population model', 26993, 28124, '65', 'The equal-rate limit'),
 ('Read the curve and revise the model', 28124, 29161, '71', 'Why the curve starts flat'),
 ('Read the curve and revise the model', 29161, 30530, '72', 'The slow process sets the tail'),
 ('Read the curve and revise the model', 30530, 31828, '73', 'One curve, two possible assignments'),
 ('Read the curve and revise the model', 31828, 33531, '74', 'How the model meets the data')]
