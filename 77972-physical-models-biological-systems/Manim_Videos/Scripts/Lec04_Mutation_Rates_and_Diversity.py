"""Course 77972 · 2026-11-10 · render Lecture04 and Lecture04Keyframe."""
import json
from pathlib import Path

from manim import (
    Axes, Circle, Dot, DOWN, FadeIn, FadeOut, Indicate, LaggedStartMap, LEFT,
    Line, MathTex, MoveAlongPath, Rectangle, RIGHT, Scene, Text, UP, VGroup, config,
)

HERE = Path(__file__).resolve().parent
FPS = 30
BG, BLUE, GOLD, GREEN, RED, GRAY = (
    "#1c1c1c", "#3b82f6", "#fbbf24", "#22c55e", "#ef4444", "#9ca3af"
)

# Scene title, followed by visual cue, equations, and spoken paragraph for each beat.
STORY = [
    ("When did resistance appear?", [
        ("cultures", [], """Imagine eight bacterial family histories, all beginning the same way. At the end, a challenge reveals which cells carry a heritable resistance trait. Some histories leave no survivors. Some leave a few. One leaves a large cluster. Was resistance produced by the challenge itself, or did it arise earlier and become visible only at the end? The Luria Delbruck fluctuation test answers by comparing how much the outcomes vary across independent cultures."""),
        ("trees", [], """Follow the two family trees. In the upper tree, a change occurs as soon as the first daughter appears. Each descendant of that daughter inherits the change, so four marked cells appear at the right edge. In the lower tree the change occurs at the final split, and there is just one marked cell. Each tree contains one mutation event. The four to one difference in the final count comes entirely from the time available for the clone to grow."""),
        ("", [
            r"N=2^G,\qquad \lambda_g=\mu\,2^{g-1},\qquad a_g=2^{G-g}",
            r"N_g\sim\mathrm{Poisson}(\lambda_g),\quad M=\sum_g N_g,\quad X=\sum_g a_gN_g",
        ], """The model starts with one cell and doubles synchronously, without deaths. Capital G is the final generation. At generation g, the previous generation supplies two to the g minus one division opportunities. Each division has a small probability mu of producing a resistant daughter. We approximate the number of events there, N sub g, by an independent Poisson variable with mean lambda sub g. Each event contributes a sub g final descendants. Capital M counts events. Capital X counts their descendants."""),
        ("", [
            r"K=\sum_{g=1}^G2^{g-1}=2^G-1=N-1,\qquad \Lambda=\mathbb E[M]=\mu K",
            r"\lambda_g=\mu_{\rm cell}N_0 2^g\quad\text{in the per-cell convention}",
        ], """The opportunities form a geometric series starting at one. Its sum is final population minus one. Multiplying by mu gives capital lambda, the mean number of events. The notes also record a per-cell convention that counts cells after the split, with initial population N zero. Each split gives twice as many daughters as divisions, so for the same event mean the per-cell coefficient is half the per-division coefficient. Keep one convention throughout. The independent Poisson approximation ignores overlapping clones, repeat mutations, and susceptible depletion."""),
    ]),
    ("Generating functions and jackpots", [
        ("", [
            r"G_X(s)=\sum_{x\ge0}\Pr(X=x)s^x=\mathbb E[s^X]",
            r"s^X=\prod_g(s^{a_g})^{N_g}",
            r"\mathbb E[t^{N_g}]=e^{-\lambda_g}\sum_{n\ge0}\frac{(\lambda_gt)^n}{n!}=e^{\lambda_g(t-1)}",
        ], """Think of a generating function as a shelf of probabilities, with shelf number x marked by the power s to the x. The mutant count is a sum of clone sizes, so inside the expectation, the power turns into a product. For one generation, put t equal to s raised to the clone size. The expectation of t raised to the event count then sums the Poisson probabilities multiplied by t to the n. The resulting series is the exponential series with argument lambda times t."""),
        ("", [
            r"G_X(s)=\prod_g e^{\lambda_g(s^{a_g}-1)}=\exp\!\left[\sum_g\lambda_g(s^{a_g}-1)\right]",
            r"G_X(1)=1,\qquad G_X(0)=\Pr(X=0)=e^{-\Lambda}=e^{-\mu K}",
        ], """Independence lets us multiply the separate expected values. Combining the exponentials adds their exponents. At s equal to one every term in the exponent cancels, so the probabilities sum to one. At zero, only the constant coefficient survives. Every clone size is positive, so the same calculation has a direct interpretation. A culture contains zero mutants exactly when every generation contains zero events. Each factor then contributes the probability exponential of minus lambda."""),
        ("weights", [
            r"\mathbb E[X]=G_X'(1)=\sum_g\lambda_g a_g=\mu G2^{G-1}",
            r"\lambda_g a_g=\mu\,2^{g-1}2^{G-g}=\mu\,2^{G-1}",
        ], """Differentiating once at one brings down the mutant count. Equivalently, each generation contributes the expected number of events times the size of one clone. Shift the event one generation later. There are twice as many divisions, but each clone is half as large. The two effects cancel in the mean, which is why the blue bars are all the same height. Add capital G equal contributions to get the stated mean."""),
        ("variance", [
            r"\operatorname{Var}(X)=\sum_g a_g^2\lambda_g",
            r"=\mu\,2^{G-1}\sum_{g=1}^G2^{G-g}=\mu\,2^{G-1}(2^G-1)",
            r"\frac{\operatorname{Var}(X)}{\mathbb E[X]}=\frac{2^G-1}{G}",
        ], """Variance treats the clone multiplier differently. Multiplying a random count by a doubles its scale when a doubles, and squares that multiplier in the variance. Independent generations contribute additive variances, and a Poisson count has variance lambda. Factor out the mean contribution per generation and one power of the clone size remains. Its geometric sum gives the result. At six generations the ratio is sixty-three over six. For independent induced events with a Poisson final count the ratio would be one. With few cultures, the earliest jackpots can easily escape observation."""),
    ]),
    ("What zero cultures tell us", [
        ("zeros", [
            r"p_0=e^{-\mu K},\qquad C_0\sim\mathrm{Binomial}(C,p_0)",
            r"\mathcal L(\mu)=\binom C{C_0}p_0^{C_0}(1-p_0)^{C-C_0}",
        ], """Here each square stands for one culture, and blue identifies cultures containing zero mutants. The occupied category includes any positive count, from a single cell to a jackpot. For capital C independent cultures of comparable size, capital C zero counts how many are empty. Its distribution is binomial. Each empty culture supplies a factor p zero, each occupied one supplies one minus p zero, and the binomial coefficient counts which cultures could have been empty."""),
        ("", [
            r"\ell(p_0)=\mathrm{const}+C_0\ln p_0+(C-C_0)\ln(1-p_0)",
            r"\ell'(p_0)=\frac{C_0}{p_0}-\frac{C-C_0}{1-p_0}=0",
            r"\widehat p_0=\frac{C_0}{C},\qquad \widehat\mu=-\frac{\ln(C_0/C)}{K}",
        ], """The logarithm turns the likelihood into a sum. Differentiate it with respect to p zero. The empty count contributes a positive term and the occupied count contributes a negative one. Set their sum to zero and cross multiply. The terms containing p zero collect into capital C times p zero, giving the observed empty fraction as the maximizing probability. The second derivative is negative in the interior. Invert the exponential to express that maximum as a mutation probability per division."""),
        ("", [
            r"C=100,\quad C_0=37,\qquad \widehat\mu=-\ln(0.37)/K\approx0.994/K",
            r"C_0=C:\ \widehat\mu=0\qquad C_0=0:\ \widehat\mu\longrightarrow\infty",
        ], """In the notes' example, thirty-seven out of a hundred cultures are empty. The minus log is just under one, so the estimated mean number of events is about one per culture. Divide by the number of opportunities to obtain the per-division probability. If every culture is empty, the likelihood peaks at zero mutation probability. If none is empty, the model has no finite maximum for mu. The zero method trades information about positive counts for immunity to their enormous range. It still relies on reliable detection and a common opportunity count."""),
    ]),
    ("Shannon entropy and Hill numbers", [
        ("abundance", [
            r"H=-\sum_i p_i\ln p_i,\qquad D_1=e^H",
            r"p_i=1/m\ \forall i\quad\Longrightarrow\quad H=\ln m,\quad D_1=m",
        ], """Turn now from family histories to a community of species. Pick one individual at random. The chance of picking species i is its relative abundance, p sub i. There are more surprises when the two colors occur equally often. In the skewed community you could guess blue most of the time and do fairly well. The surprise associated with an outcome of probability p is minus the natural log of p. Average surprise gives Shannon entropy in nats. Exponentiating gives the number of equally abundant species with that entropy."""),
        ("", [
            r"S(q)=\sum_i p_i^q,\qquad H_q=\frac{\ln S(q)}{1-q},\qquad D_q=e^{H_q}",
            r"\lim_{q\to1}H_q=-\frac{S'(1)}{S(1)}=-\sum_i p_i\ln p_i",
        ], """Can we vary how much importance a rare species gets? Take each abundance to the power q. For q above one, small probabilities shrink rapidly. Apply the logarithm and divide by one minus q to get Renyi entropy. Exponentiating gives the Hill number. At q equal to one the expression for entropy has zero over zero, because abundances sum to one. Differentiate numerator and denominator with respect to q. The derivative of p to the q is p to the q times log p. The limit recovers Shannon entropy."""),
        ("", [
            r"D_0=m,\qquad D_1=e^H,\qquad D_2=1/\sum_i p_i^2,\qquad D_\infty=1/p_{\max}",
            r"p=(2/3,1/3):\quad 2,\quad 1.89,\quad 1.80,\quad 1.50",
        ], """At order zero each observed species contributes one to the sum. At order two the sum of squares is the probability that two independent draws match. Its reciprocal is the inverse Simpson effective count. At very high order, factor the largest probability out of the power sum. The remaining factor stays between one and the number of species. Its exponent tends to zero, leaving one over the largest probability. For abundances two thirds and one third, the four benchmark orders give the descending values shown."""),
        ("hill", [], """A whole curve gives more information than a single index. For two equally abundant species the curve is flat at two. Indeed the power sum for m equally abundant species is m to the one minus q, and taking the reciprocal exponent gives m. For the uneven pair, increasing q shifts attention toward the common species. Richness can jump when sampling detects a rare species for the first time. The higher orders are generally less sensitive to such detections. Report which order you use and what your sampling can resolve."""),
    ]),
    ("What if two species are similar?", [
        ("", [
            r"Z_{ii}=1,\qquad 0\le Z_{ij}\le1,\qquad (Z\mathbf p)_i=\sum_j Z_{ij}p_j",
            r"Z=I\ \Longrightarrow\ (Z\mathbf p)_i=p_i",
        ], """Imagine drawing an individual and trying to find others like it. With exact species matching, the fraction like species i is simply p sub i. If nearby species are partly similar, include a fraction of their abundance as well. In matrix Z, row i tells us how much each other species contributes to the resemblance of a draw of type i. The weighted sum is its ordinary, or similarity-adjusted, abundance. Two close relatives can then behave like a single common group."""),
        ("", [
            r"{}^qD_Z(\mathbf p)=\left[\sum_i p_i(Z\mathbf p)_i^{q-1}\right]^{1/(1-q)}",
            r"{}^1D_Z=\exp\!\left[-\sum_i p_i\ln (Z\mathbf p)_i\right]",
        ], """In the Hill formula, write p to the q as the sampling weight p times p to the q minus one. Keep the sampling weight, and replace the second abundance by the similarity-adjusted abundance. This gives Leinster Cobbold diversity. The order-one limit follows by the same differentiation as before, now using the log of the adjusted abundance. If Z is the identity, only exact species matches contribute and we recover the original Hill spectrum."""),
        ("similarity", [
            r"p=(1/2,1/2),\quad (Z\mathbf p)_i=(1+z)/2,\quad {}^qD_Z=2/(1+z)",
        ], """Consider two equally abundant species whose mutual similarity is z. For either species, its own half contributes fully and the other half contributes z times one half. Both adjusted abundances are equal. Because the sampling weights sum to one, the power sum is just that common abundance to the q minus one. After taking the outer power, it becomes the reciprocal. The curve runs from two distinct species at zero similarity to one effective species at complete similarity. This equal-adjusted-abundance example gives the same result at every order."""),
        ("pairs", [
            r"Q=\sum_{ij}p_ip_jd_{ij},\qquad d_{ii}=0",
            r"d_{ij}=1\ (i\ne j):\quad Q=1-\sum_i p_i^2=1-1/D_2",
            r"Z_{ij}=1-d_{ij}:\quad {}^2D_Z=1/(1-Q)",
        ], """Rao's quadratic diversity asks a different sampling question. Draw two individuals independently and average their dissimilarity. In this grid, each square is an ordered pair. Same-species pairs contribute zero. If all cross-species distances are one, the sum is exactly the probability of different species, the Gini Simpson index. Inverse Simpson instead reports an effective number. If similarity is one minus dissimilarity, mean similarity is one minus Q, and the reciprocal of that mean is the similarity-sensitive effective count at order two."""),
    ]),
    ("Reading diversity on the tree of life", [
        ("phylogeny", [
            r"Z_{ij}=e^{-d_{ij}/\ell}\qquad\text{one possible distance-to-similarity map}",
        ], """On a phylogenetic tree, two leaves can be close because they share a recent ancestor. Compare two equally weighted samples with the same number of leaves highlighted. The upper pair shares a short path through a nearby ancestor. The lower pair crosses a deep split. If paths measure evolutionary distance, the lower pair is less similar and yields greater effective diversity under the displayed map. The scale ell has the same units as distance. Increasing it makes any fixed distance count as more similar. Tree inference and the conversion scale are modeling choices."""),
        ("", [
            r"\text{Same species: }1\qquad\text{Same genus: }0.8",
            r"\text{Same family only: }0.5\qquad\text{Otherwise: }0",
        ], """When only taxonomy is available, we can assign illustrative similarities by rank. Here distinct species in one genus get point eight, and distinct genera in one family get point five. These values encode a judgment about resemblance. The notes contrast a pond with ten green frog species and another with a frog, a fish, and a turtle. The first has higher richness. The second can have higher similarity-sensitive diversity if the frog species resemble one another strongly enough."""),
        ("habitats", [
            r"D_0(A)=4>3=D_0(B),\qquad {}^2D_Z(A)=4/(1+3\cdot0.8)<3={}^2D_Z(B)",
        ], """The canopy butterfly comparison illustrates how a ranking can reverse. For a numerical illustration, give habitat A four equally common close relatives and habitat B three equally common distinct species. Each species in A gets its own quarter plus point eight times the other three quarters, so its adjusted abundance is point eight five. The effective count is about one point one eight, below B's three. The counts and coefficients on screen are illustrative. The lecture's comparison concerns habitats whose butterflies span different numbers of genera."""),
        ("", [
            r"D_q\ \longrightarrow\ {}^qD_Z(\mathbf p)",
            r"\Pr(X=0)=e^{-\mu K}\qquad\qquad {}^2D_Z=\frac{1}{1-Q}\quad(Z=1-d)",
        ], """The lecture also compares gut samples from a lean child and an obese mother. Adding sequence similarity can reduce the effective counts and change the ordering of the profiles, because several bacterial types may be close relatives. The comparison is between two individuals and cannot establish a causal relationship with body weight. How bacterial types are defined is itself a modeling decision. Both halves of the lecture turn on what a count represents. In the first, descendant counts amplify early events. In the second, many named types can represent fewer distinguishable groups."""),
    ]),
]


def heading(title):
    label = Text("77972   /   10 NOVEMBER 2026", font_size=19, color=GRAY)
    name = Text(title, font_size=43)
    group = VGroup(label, name).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    group.to_corner(UP + LEFT, buff=0.47)
    rule = Line([-6.6, 2.55, 0], [6.6, 2.55, 0], color=GRAY, stroke_width=1)
    return VGroup(group, rule)


def caption(value):
    return Text(value, font_size=22, color=GRAY)


def tree(early, y):
    nodes = {}
    lines = VGroup()
    dots = VGroup()
    for g in range(4):
        for i in range(2**g):
            point = [-3 + 2 * g, y + ((i + 0.5) / 2**g - 0.5) * 1.7, 0]
            mutant = (g > 0 and i >= 2**(g - 1)) if early else (g == 3 and i == 7)
            node = Dot(point, radius=0.062 if g == 3 else 0.1, color=GOLD if mutant else BLUE)
            nodes[g, i] = node
            dots.add(node)
            if g:
                lines.add(Line(nodes[g - 1, i // 2].get_center(), point,
                               color=GOLD if mutant else GRAY, stroke_width=2))
    return VGroup(lines, dots, caption("Early event · 4 descendants" if early else
                                     "Late event · 1 descendant").move_to([0, y - 1.02, 0]))


def bars(values, labels, colors, height=1.7):
    items = VGroup()
    for index, (value, label, color) in enumerate(zip(values, labels, colors)):
        bar = Rectangle(width=0.75, height=height * value, color=color,
                        fill_opacity=0.85, stroke_width=0).move_to([index * 1.17, height * value / 2, 0])
        items.add(VGroup(bar, caption(label).move_to([index * 1.17, -0.28, 0])))
    return items


def plot(kind):
    sim = kind == "similarity"
    axes = Axes(x_range=[0, 1, 0.5] if sim else [0, 6, 2],
                y_range=[1, 2.2, 0.5], x_length=6.4, y_length=2.28,
                tips=False, axis_config={"color": GRAY, "include_numbers": True, "font_size": 23})
    axes_labels = axes.get_axis_labels(MathTex("z" if sim else "q"),
                                      MathTex(r"{}^qD_Z" if sim else r"D_q"))
    if sim:
        curve = axes.plot(lambda z: 2 / (1 + z), x_range=[0, 1], color=GOLD)
        marks = VGroup(Dot(axes.c2p(0, 2), color=BLUE), Dot(axes.c2p(1, 1), color=GREEN),
                       MathTex("0", font_size=25).next_to(axes.c2p(0, 1), DOWN, buff=0.10))
    else:
        def unequal(q):
            p = (2 / 3, 1 / 3)
            if abs(q - 1) < 1e-5:
                from math import exp, log
                return exp(-sum(v * log(v) for v in p))
            return sum(v**q for v in p)**(1 / (1 - q))

        curve = VGroup(axes.plot(unequal, x_range=[0, 6], color=GOLD),
                       axes.plot(lambda q: 2, x_range=[0, 6], color=BLUE))
        marks = VGroup(Text("Equal pair", color=BLUE, font_size=22),
                       Text("2/3 and 1/3", color=GOLD, font_size=22)).arrange(DOWN, aligned_edge=LEFT)
        marks.next_to(axes, RIGHT, buff=0.55)
    return VGroup(axes, axes_labels, curve, marks)


def phylogeny():
    nodes = {"root": (-3, 0), "upper": (-0.5, 0.95), "lower": (-0.5, -0.95),
             "A": (2.5, 1.5), "B": (2.5, 0.5), "C": (2.5, -0.5), "D": (2.5, -1.5)}
    edges = VGroup()
    for parent, child in [("root", "upper"), ("root", "lower"), ("upper", "A"),
                          ("upper", "B"), ("lower", "C"), ("lower", "D")]:
        x, y = nodes[parent]
        u, v = nodes[child]
        color = GOLD if child in ("A", "B") else BLUE
        edges.add(Line([x, y, 0], [x, v, 0], color=color, stroke_width=3),
                  Line([x, v, 0], [u, v, 0], color=color, stroke_width=3))
    leaves = VGroup(*(Text(name, color=GOLD if name in ("A", "B") else BLUE, font_size=24)
                      .move_to([2.85, nodes[name][1], 0]) for name in "ABCD"))
    return VGroup(edges, leaves, caption("Short path: A to B   ·   Deep split: A to D").move_to([0, -1.95, 0]))


def visual(cue):
    if cue == "trees":
        return VGroup(tree(True, 1.15), tree(False, -1.1))
    if cue == "cultures":
        groups = VGroup()
        for count in [0, 1, 0, 2, 0, 1, 12, 0]:
            dish = Circle(radius=0.52, color=GRAY, stroke_width=2)
            colonies = VGroup(*(Dot([0.19 * (i % 4 - 1.5), 0.19 * (i // 4 - 1), 0],
                                    radius=0.049, color=GOLD) for i in range(count)))
            groups.add(VGroup(dish, colonies, caption(str(count)).next_to(dish, DOWN, buff=0.2)))
        groups.arrange(RIGHT, buff=0.26)
        return VGroup(groups, caption("Illustrative survivor counts").next_to(groups, DOWN, buff=0.45))
    if cue in ("weights", "variance"):
        variance = cue == "variance"
        graph = bars([1, 0.5, 0.25, 0.125] if variance else [1] * 4,
                     ["g = 1", "g = 2", "g = 3", "g = 4"],
                     [GOLD if variance else BLUE] * 4)
        return VGroup(graph, caption("Relative variance contribution" if variance else
                                     "Relative mean contribution").next_to(graph, UP, buff=0.15))
    if cue == "zeros":
        grid = VGroup(*(Rectangle(width=0.16, height=0.16, stroke_width=1, color=GRAY,
                                  fill_color=BLUE if i < 37 else GRAY,
                                  fill_opacity=1 if i < 37 else 0.28) for i in range(100)))
        grid.arrange_in_grid(rows=5, cols=20, buff=0.065)
        return VGroup(grid, caption("100 cultures   ·   37 empty").next_to(grid, DOWN, buff=0.24))
    if cue in ("abundance", "habitats"):
        if cue == "abundance":
            values = [([0.5, 0.5], [BLUE, GOLD], "Equal"), ([2/3, 1/3], [BLUE, GOLD], "Unequal")]
        else:
            values = [([0.25] * 4, [BLUE] * 4, "A · close relatives"),
                      ([1/3] * 3, [BLUE, GOLD, GREEN], "B · distinct species")]
        diagrams = VGroup()
        for probabilities, colors, label in values:
            group = bars(probabilities, [str(round(p, 2)) for p in probabilities], colors, 2.4)
            diagrams.add(VGroup(group, caption(label).next_to(group, UP, buff=0.18)))
        return diagrams.arrange(RIGHT, buff=1.25, aligned_edge=DOWN)
    if cue in ("hill", "similarity"):
        return plot(cue)
    if cue == "pairs":
        cells = VGroup()
        for i in range(4):
            color = BLUE if i in (0, 3) else GOLD
            square = Rectangle(width=0.8, height=0.53, color=color, fill_opacity=0.18)
            cell = VGroup(square, MathTex(["AA", "AB", "BA", "BB"][i], font_size=29).move_to(square))
            cells.add(cell)
        cells.arrange_in_grid(rows=2, cols=2, buff=0.10)
        return VGroup(cells, caption("Two independent draws").next_to(cells, RIGHT, buff=0.4))
    if cue == "phylogeny":
        return phylogeny()
    raise ValueError(cue)


def composition(cue, equations):
    formulas = VGroup(*(MathTex(eq, font_size=42) for eq in equations))
    if formulas:
        formulas.arrange(DOWN, buff=0.46)
        if formulas.width > 12.6:
            formulas.scale_to_fit_width(12.6)
    diagram = visual(cue) if cue else VGroup()
    if diagram:
        height = 2.56 if formulas else 4.8
        if diagram.height > height:
            diagram.scale_to_fit_height(height)
        if diagram.width > 12.5:
            diagram.scale_to_fit_width(12.5)
    body = VGroup(*(item for item in (diagram, formulas) if item)).arrange(DOWN, buff=0.42)
    if body.height > 5.65:
        body.scale_to_fit_height(5.65)
    return body.move_to([0, -0.51, 0]), diagram, formulas


class StrictSyncScene(Scene):
    def hold_to(self, target):
        remaining = target - round(self.renderer.time * FPS)
        assert remaining >= 0, f"Animation exceeded cue by {-remaining} frames"
        if remaining:
            # Cairo truncates duration / dt, so bias exact holds above the frame boundary.
            self.wait((remaining + 1e-7) / FPS, frozen_frame=True)
        assert round(self.renderer.time * FPS) == target

    def construct(self):
        assert config.frame_rate == FPS
        timing = iter(json.loads((HERE / "lec04_timing.json").read_text()))
        self.camera.background_color = BG
        current_header = VGroup()
        old_body = VGroup()
        start = 0
        for title, beats in STORY:
            self.next_section(title)
            self.remove(current_header)
            current_header = heading(title)
            self.add(current_header)
            for cue, equations, _ in beats:
                frames = next(timing)
                body, diagram, formulas = composition(cue, equations)
                if old_body:
                    self.remove(old_body)
                if cue == "trees":
                    self.play(FadeIn(diagram[0]), run_time=0.8)
                    self.hold_to(start + round(0.48 * frames))
                    self.play(FadeIn(diagram[1]), run_time=0.8)
                elif diagram:
                    self.play(LaggedStartMap(FadeIn, diagram, lag_ratio=0.15), run_time=0.8)
                for index, formula in enumerate(formulas):
                    if index:
                        self.hold_to(start + round(frames * index / len(formulas)))
                    self.play(FadeIn(formula, shift=0.12 * UP), run_time=0.6)
                if cue == "cultures":
                    self.hold_to(start + round(0.30 * frames))
                    self.play(Indicate(diagram[0][6], color=GOLD), run_time=1.0)
                elif cue in ("hill", "similarity"):
                    self.hold_to(start + round(0.72 * frames))
                    curve = diagram[2] if cue == "similarity" else diagram[2][0]
                    marker = Dot(curve.get_start(), color=GREEN, radius=0.10)
                    self.play(FadeIn(marker), run_time=0.3)
                    self.play(MoveAlongPath(marker, curve), run_time=3)
                    self.play(FadeOut(marker), run_time=0.3)
                    self.remove(marker)
                if cue == "similarity":
                    self.play(Indicate(diagram[3][0], color=BLUE),
                              Indicate(diagram[3][1], color=GREEN), run_time=1.0)
                start += frames
                self.hold_to(start)
                old_body = VGroup(diagram, *formulas)
                self.remove(diagram, *diagram, *formulas)
                self.add(old_body)
                print(f"StrictSync {start} frames · {start/FPS:.3f}s", flush=True)
        assert next(timing, None) is None
        self.wait(2)


class Lecture04(StrictSyncScene):
    """Full six-scene lecture."""


class Lecture04Keyframe(Scene):
    def construct(self):
        self.camera.background_color = BG
        cue, equations, _ = STORY[4][1][2]
        body, _, _ = composition(cue, equations)
        self.add(heading("When similar species count as one"), body)
