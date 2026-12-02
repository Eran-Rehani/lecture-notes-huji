"""Course 77972, recording 2026-12-01 (efdb88ae-071e-4e4a-be5d-b50a0075e26c).

Source: Lec07_Stochastic_Kinetics_and_Master_Equations.tex, sections on
the immigration–death model and the master equation (eq:l07-master).
"""

from math import isclose

from manim import (
    DOWN, LEFT, RIGHT, UP, Arrow, Circle, Create, Dot, FadeIn, FadeOut,
    LaggedStartMap, Line, MathTex, MoveAlongPath, ReplacementTransform,
    RoundedRectangle, Scene, Text, VGroup, linear,
)

BACKGROUND = "#1c1c1c"
INK = "#f3f4f6"
MUTED = "#aeb7c5"
BLUE = "#3b82f6"
GOLD = "#fbbf24"
GAIN = "#22c55e"
LOSS = "#ef4444"


class ProbabilityFlow(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND

        kicker = Text("77972  /  STOCHASTIC KINETICS", color=MUTED, font_size=19)
        title = Text("How probability flows", color=INK, font_size=50)
        header = VGroup(kicker, title).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        header.move_to(2.98 * UP).to_edge(LEFT, buff=0.65)
        hook = Text(
            "How does the fraction of cells with two mRNA copies change?",
            color=INK, font_size=28,
        ).next_to(header, DOWN, buff=0.29, aligned_edge=LEFT)

        # Reuse the notes' rates for an illustrative ensemble.
        # Flows count expected single jumps to first order.
        synthesis_rate = 2
        clearance_rate = 0.5
        dt = 0.05
        cell_counts = {1: 200, 2: 600, 3: 200}
        sizes = {
            (1, 2): synthesis_rate * cell_counts[1] * dt,
            (3, 2): 3 * clearance_rate * cell_counts[3] * dt,
            (2, 3): synthesis_rate * cell_counts[2] * dt,
            (2, 1): 2 * clearance_rate * cell_counts[2] * dt,
        }
        next_count = cell_counts[2] + sizes[1, 2] + sizes[3, 2] - sizes[2, 3] - sizes[2, 1]
        assert tuple(sizes.values()) == (20, 15, 60, 30) and isclose(next_count, 545)

        centers = {n: 4.15 * (n - 2) * RIGHT + 0.35 * UP for n in cell_counts}
        nodes, molecules, counts = {}, {}, {}
        for n, center in centers.items():
            color = GOLD if n == 2 else BLUE
            nodes[n] = Circle(
                radius=0.66, color=color, stroke_width=2.6,
                fill_color=color, fill_opacity=0.10,
            ).move_to(center)
            molecules[n] = VGroup(
                *(Dot(radius=0.073, color=color) for _ in range(n))
            ).arrange(RIGHT, buff=0.09).move_to(center + 0.16 * UP)
            caption = Text(f"{n} {'copy' if n == 1 else 'copies'}", font_size=18, color=INK)
            molecules[n].add(caption.move_to(center + 0.19 * DOWN))
            counts[n] = Text(
                f"{cell_counts[n]} cells", font_size=25, color=color,
            ).move_to(center + 1.43 * DOWN)

        self.play(FadeIn(header, shift=0.12 * UP), FadeIn(hook), run_time=1.4)
        self.wait(1)
        groups = VGroup(*(VGroup(nodes[n], molecules[n], counts[n]) for n in centers))
        self.play(LaggedStartMap(FadeIn, groups, lag_ratio=0.23), run_time=1.7)

        params = MathTex(
            r"\beta_s=2\,\mathrm{min}^{-1},\qquad",
            r"k_\phi=0.5\,\mathrm{min}^{-1}\ \text{per copy},\qquad",
            r"\Delta t=0.05\,\mathrm{min}",
            font_size=34, color=MUTED,
        ).move_to(1.78 * DOWN)
        self.play(FadeIn(params))
        self.wait(1.3)

        flows = {}
        for (start, end), size in sizes.items():
            direction = 1 if end > start else -1
            vertical = direction * 0.29 * UP
            color = GAIN if end == 2 else LOSS
            edge = Arrow(
                centers[start] + direction * 0.66 * RIGHT + vertical,
                centers[end] - direction * 0.66 * RIGHT + vertical,
                buff=0.04, stroke_width=4, tip_length=0.16, color=color,
            )
            reaction = "synthesis" if direction == 1 else "clearance"
            label = Text(f"{size:.0f} via {reaction}", font_size=22, color=color)
            label.next_to(edge, UP if direction == 1 else DOWN, buff=0.13)
            flows[start, end] = VGroup(edge, label)

        def show_flows(keys, caption):
            first, second = (flows[key] for key in keys)
            self.play(
                Create(first[0]), Create(second[0]), FadeIn(first[1]),
                FadeIn(second[1]), FadeIn(caption), run_time=1.2,
            )
            pulses = [Dot(edge.get_start(), radius=0.083, color=INK) for edge, _ in (first, second)]
            paths = [Line(edge.get_start(), edge.get_end()) for edge, _ in (first, second)]
            self.add(*pulses)
            self.play(
                *(MoveAlongPath(pulse, path, rate_func=linear)
                  for pulse, path in zip(pulses, paths, strict=True)),
                run_time=1.2,
            )
            self.remove(*pulses)

        add_caption = Text(
            "Gains come from cells with one or three copies.", font_size=26, color=GAIN,
        ).move_to(2.50 * DOWN)
        show_flows(((1, 2), (3, 2)), add_caption)
        self.wait(1.5)
        remove_caption = Text(
            "Losses come from cells leaving the two-copy group.", font_size=26, color=LOSS,
        ).move_to(3.03 * DOWN)
        show_flows(((2, 3), (2, 1)), remove_caption)
        self.wait(1.7)

        result = MathTex(
            "600", "+20+15", "-60-30", r"\approx 545\ \text{expected cells}",
            font_size=41, color=INK,
        ).move_to(2.62 * DOWN)
        result[1].set_color(GAIN)
        result[2].set_color(LOSS)
        first_order = Text(
            "Illustrative population of 1,000 cells • first order in the time step",
            font_size=21, color=MUTED,
        ).move_to(3.24 * DOWN)
        self.play(FadeOut(add_caption), FadeOut(remove_caption), FadeIn(result), FadeIn(first_order))
        self.wait(3.2)

        definition = MathTex(
            r"P_\ell(t)=\Pr\bigl(Y(t)=\ell\bigr)",
            r"\qquad\text{where }Y(t)\text{ is the mRNA copy number.}",
            font_size=35, color=INK,
        ).set_y(hook.get_y()).align_to(hook, LEFT)
        rates = MathTex(
            r"\beta_s\ \text{is the synthesis rate},\qquad",
            r"k_\phi\ \text{is the clearance rate per copy}.",
            font_size=28, color=MUTED,
        ).next_to(definition, DOWN, buff=0.19, aligned_edge=LEFT)

        states = {1: r"\ell-1", 2: r"\ell", 3: r"\ell+1"}
        rate_terms = {
            (1, 2): r"\beta_s P_{\ell-1}",
            (3, 2): r"k_\phi(\ell+1)P_{\ell+1}",
            (2, 3): r"\beta_s P_\ell",
            (2, 1): r"k_\phi\ell P_\ell",
        }
        state_updates = []
        for n, state in states.items():
            color = GOLD if n == 2 else INK
            symbol = MathTex(state, font_size=39, color=color).move_to(centers[n])
            mass = MathTex(rf"P_{{{state}}}(t)", font_size=34, color=color).move_to(counts[n])
            state_updates.extend((
                ReplacementTransform(molecules[n], symbol), ReplacementTransform(counts[n], mass),
            ))
        flow_updates = []
        for key, (edge, old_label) in flows.items():
            label = MathTex(rate_terms[key], font_size=32, color=old_label.color)
            label.next_to(edge, UP if key[1] > key[0] else DOWN, buff=0.13)
            flow_updates.append(ReplacementTransform(old_label, label))

        flux_note = Text(
            "Each flux is the transition rate times the probability at the departure state.",
            font_size=24, color=MUTED,
        ).move_to(1.76 * DOWN)
        self.play(
            ReplacementTransform(hook, definition), FadeIn(rates), *state_updates, *flow_updates,
            ReplacementTransform(params, flux_note), FadeOut(result), FadeOut(first_order),
            run_time=1.6,
        )
        self.wait(2.6)

        equation = MathTex(
            r"\frac{\mathrm{d}P_\ell}{\mathrm{d}t}=",
            r"\beta_sP_{\ell-1}+k_\phi(\ell+1)P_{\ell+1}",
            r"-(\beta_s+k_\phi\ell)P_\ell",
            font_size=44, color=INK,
        ).move_to(2.65 * DOWN)
        equation[1].set_color(GAIN)
        equation[2].set_color(LOSS)
        panel = RoundedRectangle(
            width=equation.width + 0.75, height=1.12, corner_radius=0.14,
            fill_color="#252933", fill_opacity=1, stroke_color="#48505c", stroke_width=1.2,
        ).move_to(equation)
        takeaway = Text(
            "Probability gained at one copy number is lost at its neighbor.",
            font_size=23, color=MUTED,
        ).move_to(3.56 * DOWN)
        boundary = MathTex(r"\text{MASTER EQUATION}\quad(\ell\geq 1)", font_size=24, color=MUTED)
        boundary.to_edge(RIGHT, buff=0.68).set_y(kicker.get_y())
        self.play(FadeIn(panel), FadeIn(equation), FadeIn(boundary), run_time=1.4)
        self.play(FadeIn(takeaway))
        self.wait(2)
