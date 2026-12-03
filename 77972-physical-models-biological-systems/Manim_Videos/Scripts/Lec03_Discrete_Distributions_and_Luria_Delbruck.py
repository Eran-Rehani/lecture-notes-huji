"""Course 77972, Lecture 03. Render Lecture03 with Manim at 30 fps."""
import json
import math
from pathlib import Path

from manim import (
    Axes, Circle, Dot, DOWN, FadeIn, FadeOut, LaggedStartMap, LEFT,
    Line, MathTex, Rectangle, RIGHT, Scene, Text, UP, VGroup, config,
)

HERE = Path(__file__).resolve().parent
BG = "#1c1c1c"
BLUE, GOLD, GREEN, RED, GRAY = "#3b82f6", "#fbbf24", "#22c55e", "#ef4444", "#9ca3af"
FPS = 30

# Each beat pairs the spoken paragraph with its visual and mathematical steps.
STORY = [
    ("Bayes and the base rate", [
        ("screen", [], """Imagine ten thousand people taking the same screening test. In this hypothetical example, ninety have the condition. The test detects ninety-seven percent of those cases, so we expect about eighty-seven true positives. Now look at the far larger group without the condition. Even a false positive rate of just three percent yields about two hundred and ninety-seven false positives. A positive result puts you in the combined group."""),
        ("", [
            r"P(+)=0.97(0.009)+0.03(0.991)=0.03846",
            r"P(D\mid +)=\frac{0.97\,(0.009)}{0.03846}\approx 0.227",
        ], """To answer the question after the test, divide the true positives by all positives. The probability rises from zero point nine percent to about twenty-three percent. Sensitivity, ninety-seven percent, conditions on having the disease. The posterior conditions on the positive reading. To see why those can differ so much, follow the denominator: it counts positive readings from both groups."""),
        ("", [
            r"P(H_j\mid E)=\frac{P(E\mid H_j)P(H_j)}{P(E)}",
            r"P(E)=\sum_k P(E\mid H_k)P(H_k)",
            r"\frac{P(H_1\mid E)}{P(H_2\mid E)}=\frac{P(H_1)}{P(H_2)}\frac{P(E\mid H_1)}{P(E\mid H_2)}",
        ], """In general, start with a prior for each hypothesis. Multiply by the likelihood of the observed evidence under that hypothesis. Normalize by the sum over hypotheses. In a ratio of posteriors, that common denominator cancels, so you can update odds by multiplying by a likelihood ratio. A zero prior stays zero. And when a parameter is continuous, a density that is flat in one coordinate generally changes under a nonlinear reparameterization, through the Jacobian."""),
        ("", [r"P(E_1,E_2\mid H)=P(E_1\mid H)P(E_2\mid H)\quad\text{if conditionally independent}"], """If a second test has the same source of interference as the first, its result may carry much less new information than you expect. You can multiply the two likelihoods only under conditional independence, separately for each hypothesis. Keep one more distinction in mind: the likelihood treats the data as fixed and varies the hypothesis. Maximizing that function gives a best fitting parameter. A posterior also incorporates a prior and normalization."""),
    ]),
    ("Covariance, ranks and memory", [
        ("quadrants", [
            r"\operatorname{Cov}(L,M)=\mathbb E[(L-\mathbb E[L])(M-\mathbb E[M])]",
            r"=\mathbb E[LM]-\mathbb E[L]\mathbb E[M]",
        ], """Suppose each dot is a cell, and its coordinates are readings for two proteins. Subtract each protein's mean across cells. A cell above average in both coordinates contributes a positive product, as does one below average in both. Opposite signs contribute a negative product. Averaging gives covariance. Expanding the centered product yields the mean of the product minus the product of the means. With the same variable in both slots, covariance becomes variance."""),
        ("parabola", [
            r"\rho_{LM}=\frac{\operatorname{Cov}(L,M)}{\sqrt{\operatorname{Var}(L)\operatorname{Var}(M)}}",
            r"L\in\{-1,0,1\},\quad M=L^2,\quad \mathbb E[L^3]=0",
        ], """Covariance carries the product of the measurement units. Pearson correlation divides by both standard deviations, making it dimensionless when both are positive. Cauchy Schwarz bounds its magnitude by one, with equality for an exact straight line. Independence gives zero covariance. The reverse fails: take minus one, zero, and one equally often and square them. The two outer points cancel in the covariance, even though the square is determined exactly."""),
        ("ranks", [], """Spearman correlation applies Pearson's formula to ranks, giving tied observations their average rank. Here the spacing changes dramatically, yet the order stays the same. Rank correlation captures a monotonic trend and discards absolute spacings. An outlier can shift Pearson's coefficient, and Anscombe's quartet shows how different shapes can share numerical summaries. Inspect the scatter and residuals. A common cause can move both variables, so an intervention or a justified causal model is needed to infer direction."""),
        ("memory", [
            r"C(\tau)=\mathbb E[(X(t)-\bar X)(X(t+\tau)-\bar X)],\quad R(\tau)=C(\tau)/C(0)",
        ], """Now pair the same observable with itself at a time lag. In a stationary process, the covariance depends on the lag, so we can compare pairs at different absolute times. Replacing the ensemble average by one long trace also requires representative sampling, often justified by ergodicity. Divide by the zero lag variance and the curve starts at one. Discrete white noise has zero covariance at nonzero lag. An exponential curve illustrates finite memory, for example velocity persistence before collisions. Its decay time is a model parameter. Trends can imitate memory, and spatial lag gives a correlation length."""),
    ]),
    ("Counting independent successes", [
        ("trials", [], """A Bernoulli trial has two outcomes. Assign one to success and zero to failure. Imagine four independent trials with the same success probability. How many ways can you see two successes? You can put them in the first two places, the last two places, or in any of the other pairs. Exactly six layouts have the right count, and each specific layout has the same probability."""),
        ("", [
            r"P(L)=\binom{M}{L}p^L(1-p)^{M-L},\qquad L=0,\ldots,M",
            r"\sum_{L=0}^M P(L)=[p+(1-p)]^M=1",
        ], """Call the number of trials capital M and the number of successes capital L. One particular layout contributes p for every success and one minus p for every failure. Independence lets us multiply. The binomial coefficient chooses where the successes go, so multiply the probability of one layout by that coefficient. Summing over counts is exactly the binomial expansion of one to the power M, which normalizes the distribution."""),
        ("", [
            r"L=\sum_{i=1}^M X_i,\quad \mathbb E[X_i]=p,\quad \operatorname{Var}(X_i)=p-p^2",
            r"\mathbb E[L]=Mp,\qquad \operatorname{Var}(L)=Mp(1-p)",
        ], """The indicator for each trial equals its own square. Its mean is p and its variance is p minus p squared. The count is a sum of indicators, so the mean is the sum of their means. For the variance we also need the cross covariances to vanish, which independence guarantees. As p tends to zero or one the variance vanishes, as expected for an almost deterministic count."""),
    ]),
    ("Calibrating fluorescence by partitioning", [
        ("partition", [r"Y=\alpha M,\qquad M_1\sim\mathrm{Binomial}(M_0,1/2)"], """A detector gives fluorescence intensity, and we want molecule count. The conversion alpha includes optical and detector factors. The Rosenfeld idea uses cell division as an internal calibration. Imagine a mother with ten fluorescent molecules. One division could split them six and four, another five and five. In the idealized symmetric model each molecule goes to either daughter independently with equal probability, and the second daughter's count is whatever remains."""),
        ("", [
            r"M_2=M_0-M_1,\qquad \Delta M=M_1-M_2=2M_1-M_0",
            r"\operatorname{Var}(\Delta M\mid M_0)=4\operatorname{Var}(M_1\mid M_0)=4(M_0/4)=M_0",
            r"\operatorname{Var}(\Delta Y\mid Y_0)=\alpha^2 M_0=\alpha Y_0",
        ], """Compare divisions with a fixed mother count. Because every molecule goes somewhere, a gain on one side means an equal loss on the other. That doubles the fluctuation of the difference and multiplies its variance by four. The binomial variance is mother count divided by four, so those factors cancel. Multiplying the difference by alpha multiplies its variance by alpha squared. Replace the mother count by mother fluorescence divided by alpha. The measured variance is alpha times mother fluorescence."""),
        ("calibration", [r"\sigma_{\Delta Y}=\sqrt{\alpha}\sqrt{Y_0},\qquad M=Y/\alpha"], """Group many divisions into narrow bins of mother brightness. In each bin estimate the spread of the daughter differences. Plot that standard deviation against the square root of mother brightness. The slope is the square root of alpha, so square it to get the conversion. One daughter pair cannot provide a spread. The calculation assumes negligible synthesis, loss and measurement noise during division. Systematic asymmetry, bleaching and detector errors can change the relationship, so check the model before interpreting the fitted slope."""),
    ]),
    ("Many trials and rare events", [
        ("poisson", [r"\lambda=Mp=3\quad\text{in this illustration}"], """Hold the expected count at three. Six trials with success probability one half give a compact binomial distribution. Increase the trial count and reduce the chance per trial so the product stays fixed. The center stays in place, but the mass spreads. The variance climbs toward three because the factor one minus p tends to one. The plotted points show the Poisson probabilities for comparison."""),
        ("", [
            r"P(L)=\underbrace{\prod_{j=0}^{L-1}(1-j/M)}_{\longrightarrow 1}\frac{\lambda^L}{L!}"
            r"\underbrace{(1-\lambda/M)^M}_{\longrightarrow e^{-\lambda}}"
            r"\underbrace{(1-\lambda/M)^{-L}}_{\longrightarrow 1}",
            r"P(L)\longrightarrow e^{-\lambda}\frac{\lambda^L}{L!},\qquad \sum_{L=0}^{\infty}P(L)=1",
        ], """For the limit, hold L fixed and substitute lambda over M. The descending factorial from the binomial coefficient, divided by M to the power L, becomes a product of factors approaching one. Split off the failure term to the power M, which tends to the exponential of minus lambda. The leftover failure factor, raised to minus L, approaches one. The exponential series then sums the resulting masses to one."""),
        ("", [
            r"\mathbb E[L]=\lambda,\qquad \operatorname{Var}(L)=\lambda,\qquad F=\frac{\operatorname{Var}(L)}{\mathbb E[L]}=1",
            r"\mathbb E[L(L-1)]=\lambda^2",
        ], """For the Poisson law, multiplying a mass by L cancels one factorial factor and leaves lambda times the previous mass. Summing gives mean lambda. Multiplying by L times L minus one shifts by two places and gives the second factorial moment, lambda squared. To get variance, add the mean and subtract the squared mean. Only lambda survives. That variance to mean benchmark will help us decide whether independent rare events alone explain the count we observe."""),
    ]),
    ("The fluctuation test and jackpot lineages", [
        ("replicates", [], """In nineteen forty-three, Luria and Delbrück faced a timing question. Rare resistant colonies appeared after exposure to a bacterial virus. Did the challenge produce resistance, or did it reveal resistance that had arisen earlier? Both stories can explain the presence of a few colonies. So consider independent cultures with comparable final sizes. Under a homogeneous independent response at exposure, their count variability should be close to the Poisson benchmark. If mutations happen during growth, some cultures can have far more resistant cells than others."""),
        ("tree", [r"a_n=2^{g-n}"], """Follow the highlighted branches. An event in generation one of this four generation tree leaves eight descendants. An event in the last generation leaves one. Both starts count as one event. The difference is the number of doublings left before the final count. If an event happens in generation n, there are g minus n doublings remaining. That is the jackpot mechanism. Rare early events can dominate the variability across cultures."""),
        ("", [
            r"N=n_0 2^g,\quad \lambda_n=\mu n_0 2^n,\quad m_n\sim\mathrm{Poisson}(\lambda_n)",
            r"y_n=a_nm_n,\qquad s=\sum_{n=1}^g y_n",
        ], """The model starts with n zero founders and assumes synchronous doubling and equal growth of both lineages. In the course convention, mu is a small probability per cell opportunity in generation n, starting at generation one. The expected number of events is that probability times the number of cells at that stage. Approximate these counts by independent Poisson variables. Multiply the event count by its amplification to get the final contribution. This neglects repeated events in already mutant lineages and depletion of susceptible cells. It describes the rare regime with g times mu well below one."""),
        ("weights", [
            r"\mathbb E[y_n]=a_n\lambda_n=\mu N,\qquad \mathbb E[s]=g\mu N",
        ], """Each successive generation doubles the event opportunities and halves the clone size. Those changes cancel in the mean. Every generation contributes mu times the final population in expectation, then g such contributions add up. Imagine comparing an early event that gives eight descendants with eight times as many chances to produce one late descendant. Their average contributions can match even while their spreads differ. Variance weights clone size twice. That is the mathematical reason the early branches matter so much."""),
    ]),
    ("Generating functions and zero-culture inference", [
        ("", [
            r"G_X(z)=\mathbb E[z^X]=\sum_{x\ge0}\Pr(X=x)z^x",
            r"G_X(0)=\Pr(X=0),\quad G_X(1)=1",
            r"G_X'(1)=\mathbb E[X],\quad G_X''(1)=\mathbb E[X(X-1)]",
        ], """Think of the generating function as storing each probability next to its count, which appears as the power of z. At zero, only the constant term survives. At one, all coefficients add to one. Differentiating pulls down the count as a multiplier, and differentiating twice pulls down the count times one less. Evaluating at one from within the domain recovers the corresponding moments when finite. The moment generating function, where finite, uses the exponential of its argument in place of z."""),
        ("", [
            r"G_{X+Y}(z)=\mathbb E[z^Xz^Y]=G_X(z)G_Y(z)\quad\text{under independence}",
            r"G_m(z)=e^{-\lambda}\sum_{m\ge0}\frac{(\lambda z)^m}{m!}=e^{\lambda(z-1)}",
            r"G_{y_n}(z)=G_{m_n}(z^{a_n}),\quad G_s(z)=\exp\!\left[\sum_{n=1}^g\lambda_n(z^{a_n}-1)\right]",
        ], """A sum in the exponent becomes a product. Independence then factors the expectation, so the generating function of a sum is the product of the separate functions. For a Poisson count, the weighted series is the exponential series with argument lambda times z. Scaling a count by clone size replaces z with z raised to that size. Multiply the resulting functions over generations, and add their exponents to obtain the generating function of the total count."""),
        ("", [
            r"K(z)=\log G_s(z),\quad G_s'(1)=K'(1),\quad G_s''(1)=K'(1)^2+K''(1)",
            r"\operatorname{Var}(s)=K''(1)+K'(1)=\sum_n\lambda_na_n^2=\mu N(2^g-1)",
            r"F=\frac{2^g-1}{g}\approx\frac{N}{gn_0}",
        ], """The summary completes a variance derivation deferred in the lecture. Write K for the exponent. At one the generating function is one, so its first derivative is K prime. Its second derivative includes the square of K prime and K double prime. In the variance, the squared mean cancels. The remaining terms give lambda times clone size squared, added over generations. One power cancels the growth factor in lambda. The other gives a geometric sum. Divide by g mu N, and the ratio grows large with the number of generations."""),
        ("", [
            r"\Pr(s=0)=G_s(0)=e^{-\lambda_{\mathrm{big}}}",
            r"\lambda_{\mathrm{big}}=\mu n_0\sum_{n=1}^g2^n=2\mu(N-n_0)\approx2\mu N",
        ], """Zero final mutants means zero events in every generation in this model, since each event leaves at least one descendant. At z equal to zero all the positive powers vanish. The exponent is minus the sum of the expected event counts, called lambda big. Summing the geometric series gives twice mu times final population minus founder population. The factor of two follows from assigning opportunities to cells in generations one through g. Changing the biological definition to opportunities per division changes the conversion."""),
        ("zeros", [
            r"q=e^{-\lambda_{\mathrm{big}}},\quad L\propto q^{c_0}(1-q)^{c-c_0}",
            r"\ell=-c_0\lambda_{\mathrm{big}}+(c-c_0)\ln(1-q)+\mathrm{const.}",
            r"\frac{d\ell}{d\lambda_{\mathrm{big}}}=-c_0+(c-c_0)\frac{q}{1-q}=0",
            r"\hat q=c_0/c,\quad \hat\lambda_{\mathrm{big}}=\ln(c/c_0)",
        ], """Use c independent cultures, and record whether each one is empty of resistant colonies. Let c zero be the number of empty cultures. Their likelihood contributes one factor q apiece. The others contribute one minus q. The number of possible arrangements is constant across parameters. Take logs and differentiate with respect to lambda big. At the maximum, rearranging gives c zero equals c times q. Thus the probability of a zero is fitted by the observed fraction. If every culture is empty the estimate is zero. If none are empty this likelihood has no finite maximum."""),
        ("", [
            r"\hat\mu=\frac{\ln(c/c_0)}{2(N-n_0)}\approx\frac{\ln(c/c_0)}{2N}",
            r"c=20,\quad c_0=5,\quad N=10^9\quad\Longrightarrow\quad\hat\mu\approx6.9\times10^{-10}",
        ], """In the lecture's illustrative example, five out of twenty cultures are empty. The fitted expected number of events is the natural log of four. With a final population of a billion and a negligible founder count, the rate is about six point nine times ten to the minus ten per cell opportunity per generation. Zero counts estimate event frequency without needing the sizes of the jackpot cultures. The large spread is a separate piece of evidence. It supports mutation before selection against the homogeneous independent induced model. Heterogeneous or correlated alternatives can also produce overdispersion and need separate evidence."""),
    ]),
]


def label(value, size=30, color="#f2f4f8"):
    return Text(value, font="Inter", font_size=size, color=color)


def formula(expression, size=40):
    item = MathTex(expression, font_size=size)
    if item.width > 12.35:
        item.scale_to_fit_width(12.35)
    return item


def plot(x_range, y_range, x_label, y_label, x_length=6, include_numbers=False):
    axes = Axes(x_range=x_range, y_range=y_range, x_length=x_length, y_length=2.45,
                tips=False, axis_config={"color": GRAY, "include_numbers": include_numbers,
                                         "font_size": 19})
    # Keep the x label under the right end even when the horizontal axis crosses at zero.
    def axis_label(value):
        return label(value[1:], 21) if value.startswith("@") else formula(value, 25)
    return axes, VGroup(axis_label(x_label).next_to(axes.x_axis, DOWN, buff=.14)
                        .align_to(axes.x_axis, RIGHT),
                        axis_label(y_label).next_to(axes.y_axis, UP, buff=.09))


def point_grid(colors, columns, radius=.09):
    dots = VGroup(*[Dot(radius=radius, color=color) for color in colors])
    return dots.arrange_in_grid(cols=columns, buff=.11)


def screen():
    rows = VGroup()
    for title, count, share, color in [
        ("With the condition", "≈87 true positives", 87 / 297, GOLD),
        ("Without the condition", "≈297 false positives", 1, BLUE),
    ]:
        bar = Rectangle(width=4.5 * share, height=.34, fill_color=color,
                        fill_opacity=.85, stroke_width=0)
        rows.add(VGroup(label(title, 26), VGroup(bar, label(count, 28, color))
                        .arrange(RIGHT, buff=.25)).arrange(DOWN, aligned_edge=LEFT, buff=.15))
    return VGroup(label("Positive results per 10,000 screened", 31),
                  rows.arrange(DOWN, aligned_edge=LEFT, buff=.48),
                  label("Prevalence 0.9%  ·  Sensitivity 97%  ·  Specificity 97%", 23, GRAY)
                  ).arrange(DOWN, buff=.34)


def scatter(kind):
    if kind == "parabola":
        points = [(-1, 1), (0, 0), (1, 1)]
        axes, labels = plot([-1.5, 1.5, 1], [-.25, 1.4, 1], "L", "M")
        curve = axes.plot(lambda x: x*x, x_range=[-1.1, 1.1], color=BLUE)
    else:
        points = [(-1.4, -1.2), (-1.2, -.5), (-.6, -.9), (-.3, .55),
                  (.35, -.4), (.6, .45), (1.1, .73), (1.45, 1.27)]
        axes, labels = plot([-1.75, 1.75, 1], [-1.55, 1.55, 1],
                            r"L-\mathbb E[L]", r"M-\mathbb E[M]")
        curve = VGroup(*[
            formula(sign, 31).move_to(axes.c2p(x, y))
            for x, y, sign in [(-1.6, 1.32, "-"), (1.63, .94, "+"),
                               (-1.63, -1.39, "+"), (1.6, -1.39, "-")]
        ])
    dots = VGroup(*[Dot(axes.c2p(x, y), color=GOLD, radius=.075) for x, y in points])
    return VGroup(axes, labels, curve, dots)


def ranks():
    groups = VGroup()
    for heading, pairs, axis in [
        ("Original observations", [(1, 1), (2, 1.25), (3, 2), (4, 4.6)], "L"),
        ("Ranked observations", [(1, 1), (2, 2), (3, 3), (4, 4)], r"\operatorname{rank}(L)"),
    ]:
        axes, labels = plot([0, 5, 1], [0, 5, 1], axis,
                            "M" if axis == "L" else r"\operatorname{rank}(M)", x_length=4.4)
        markers = VGroup(*[Dot(axes.c2p(x, y), color=c, radius=.095)
                           for (x, y), c in zip(pairs, (BLUE, GOLD, RED, GREEN), strict=True)])
        groups.add(VGroup(label(heading, 26), VGroup(axes, labels, markers)).arrange(DOWN, buff=.22))
    return groups.arrange(RIGHT, buff=.8, aligned_edge=UP)


def memory():
    axes, labels = plot([0, 5, 1], [0, 1.2, .5], r"|\tau|/\tau_c", r"R(\tau)")
    curve = axes.plot(lambda x: math.exp(-x), x_range=[0, 5], color=GOLD)
    guide = axes.get_lines_to_point(axes.c2p(1, math.exp(-1)), color=GRAY)
    return VGroup(axes, labels, curve, guide,
                  formula(r"R(\tau)=e^{-|\tau|/\tau_c}", 33).move_to(axes.c2p(3.4,.8)),
                  formula(r"e^{-1}", 25).next_to(axes.c2p(1, math.exp(-1)), UP + RIGHT, buff=.09))


def trials():
    from itertools import combinations
    rows = VGroup(*[
        VGroup(*[Dot(radius=.14, color=GOLD if col in successes else GRAY)
                 for col in range(4)]).arrange(RIGHT, buff=.27)
        for successes in combinations(range(4), 2)
    ]).arrange_in_grid(cols=2, buff=(.35, 1.2))
    return VGroup(label("Exactly two successes in four trials", 34), rows,
                  formula(r"6\text{ layouts}\qquad p^2(1-p)^2\text{ per layout}")).arrange(DOWN, buff=.5)


def partition():
    parts = VGroup()
    for title, count in [("Mother", 10), ("Daughter 1", 6), ("Daughter 2", 4)]:
        cells = point_grid([GREEN] * count, min(5, count))
        vessel = Circle(radius=.73, color=BLUE, stroke_width=3).move_to(cells)
        parts.add(VGroup(VGroup(vessel, cells), label(title, 24),
                         label(f"{count} molecules", 21, GREEN)).arrange(DOWN, buff=.16))
    parts.arrange(RIGHT, buff=1.0)
    return VGroup(parts, label("One possible partition", 22, GRAY).next_to(parts, DOWN, buff=.25))


def calibration():
    axes, labels = plot([0, 5, 1], [0, 5, 1], r"\sqrt{Y_0}", r"\sigma_{\Delta Y}")
    curve = axes.plot(lambda x: .9*x, x_range=[0, 5], color=GREEN)
    return VGroup(axes, labels, curve,
                  formula(r"\text{slope}=\sqrt{\alpha}", 30).move_to(axes.c2p(3, 1.1)))


def poisson():
    charts = VGroup()
    for count in (6, 18, 90):
        p = 3 / count
        axes, labels = plot([0, 10, 2], [0, .35, .1], "L", "P(L)", x_length=3.5,
                            include_numbers=True)
        bars, limit = VGroup(), VGroup()
        for k in range(11):
            height = math.comb(count, k) * p**k * (1-p)**(count-k) if k <= count else 0
            if height:
                bars.add(Line(axes.c2p(k, 0), axes.c2p(k, height), color=BLUE, stroke_width=8))
            limit.add(Dot(axes.c2p(k, math.exp(-3)*3**k/math.factorial(k)), radius=.041, color=GOLD))
        charts.add(VGroup(formula(fr"M={count},\ p=3/{count}", 26),
                          VGroup(axes, labels, bars, limit)).arrange(DOWN, buff=.13))
    return VGroup(charts.arrange(RIGHT, buff=.39), label("Blue stems: binomial    Gold dots: Poisson", 24)
                  ).arrange(DOWN, buff=.24)


def replicates():
    panels = VGroup()
    for heading, counts in [
        ("Homogeneous response at exposure", [3, 4, 2, 4, 3, 2]),
        ("Mutation during growth", [0, 1, 0, 2, 14, 1]),
    ]:
        axes, labels = plot([0, 7, 1], [0, 16, 4], "@Culture", "@Count", x_length=4.7,
                            include_numbers=True)
        bars = VGroup(*[
            Line(axes.c2p(i, 0), axes.c2p(i, count), stroke_width=14,
                 color=GOLD if count >= 10 else BLUE) if count
            else Dot(axes.c2p(i, 0), radius=.055, color=GRAY)
            for i, count in enumerate(counts, start=1)
        ])
        panels.add(VGroup(label(heading, 23), VGroup(axes, labels, bars)).arrange(DOWN, buff=.19))
    return VGroup(panels.arrange(RIGHT, buff=.68),
                  label("Illustrative counts with the same mean", 25, GRAY)).arrange(DOWN, buff=.32)


def tree():
    nodes, edges, headings = {}, VGroup(), VGroup()
    for n in range(5):
        x = -5.5 + 1.65*n
        headings.add(formula(str(n), 27).move_to([x, 2.14, 0]))
        for k in range(2**n):
            y = 1.87 - 3.74*(k+.5)/2**n
            color = GOLD if n and k < 2**(n-1) else GREEN if (n, k) == (4, 14) else GRAY
            node = Dot([x, y, 0], radius=.073, color=color)
            nodes[n, k] = node
            if n:
                edges.add(Line(nodes[n-1, k//2].get_center(), node.get_center(),
                               stroke_width=2.6, color=color))
    legend = VGroup(label("Early event", 28, GOLD), label("8 final descendants", 22),
                    label("Late event", 28, GREEN), label("1 final descendant", 22))
    legend.arrange(DOWN, aligned_edge=LEFT, buff=.25).move_to([3.7, .03, 0])
    generation = label("Generation", 22, GRAY).next_to(headings, UP, buff=.11)
    return VGroup(edges, VGroup(*nodes.values()), headings, generation, legend)


def weights():
    rows = VGroup()
    for heading, color, values in [
        ("Relative event opportunities", BLUE, (1, 2, 4, 8)),
        ("Descendants per event", GOLD, (8, 4, 2, 1)),
    ]:
        stacks = VGroup(*[
            VGroup(point_grid([color]*v, 2, radius=.067), formula(str(v), 28))
            .arrange(DOWN, buff=.16) for v in values
        ])
        for i, stack in enumerate(stacks):
            stack.move_to([-3 + i*2, .15, 0], aligned_edge=DOWN)
        rows.add(VGroup(label(heading, 25).next_to(stacks, UP, buff=.15), stacks))
    return rows.arrange(DOWN, buff=.29)


def zeros():
    grid = point_grid([GRAY]*5 + [GOLD]*15, 10, radius=.16)
    return VGroup(grid, label("5 zero cultures    ·    15 positive cultures", 25)).arrange(DOWN, buff=.24)


VISUALS = {
    "screen": screen, "quadrants": lambda: scatter("quadrants"),
    "parabola": lambda: scatter("parabola"), "ranks": ranks, "memory": memory,
    "trials": trials, "partition": partition, "calibration": calibration,
    "poisson": poisson, "replicates": replicates, "tree": tree, "weights": weights, "zeros": zeros,
}


class Lecture03(Scene):
    """Use measured speech boundaries as integer video-frame deadlines."""

    def header(self, title, number):
        course = label(f"77972  /  LECTURE 03     ·     {number} OF {len(STORY)}", 20, GRAY)
        heading = label(title, 42)
        return VGroup(course, heading).arrange(DOWN, aligned_edge=LEFT, buff=.16).to_corner(UP + LEFT, buff=.45)

    def beat_content(self, name, equations):
        items = VGroup()
        if name:
            figure = VISUALS[name]()
            max_height = 2.0 if len(equations) > 2 else 4.1
            if figure.height > max_height:
                figure.scale_to_fit_height(max_height)
            items.add(figure)
        for index, expression in enumerate(equations):
            equation = formula(expression)
            if index == len(equations)-1:
                equation.set_color(GOLD)
            items.add(equation)
        item_gap = .32 if name else .58
        items.arrange(DOWN, buff=item_gap)
        if items.height > 5.12:
            items.scale_to_fit_height(5.12)
        return items.move_to([0, -.57, 0])

    def wait_until_frame(self, deadline):
        remaining = deadline - round(self.renderer.time * FPS)
        assert remaining > 0, deadline
        # Cairo truncates frozen waits to whole frames.
        self.wait((remaining + 1e-5) / FPS, frozen_frame=True)
        assert round(self.renderer.time * FPS) == deadline, deadline

    def construct(self):
        self.camera.background_color = BG
        if config.save_last_frame:
            self.add(self.header(STORY[5][0], 6), self.beat_content("tree", [r"a_n=2^{g-n}"]))
            self.wait(2)
            return

        assert config.frame_rate == FPS
        timing = iter(json.loads((HERE / "lec03_timing.json").read_text()))
        header = previous = None
        for scene_index, (title, beats) in enumerate(STORY, start=1):
            self.next_section(title)
            current_header = self.header(title, scene_index)
            for beat_index, (visual, equations, _) in enumerate(beats):
                segment = next(timing)
                assert round(self.renderer.time * FPS) == segment["start"], segment
                next_content = self.beat_content(visual, equations)
                first = next_content[0]
                reveal = LaggedStartMap(FadeIn, first, lag_ratio=.12) if visual else FadeIn(first)
                transition = [reveal]
                if previous is not None:
                    transition.extend(FadeOut(item) for item in previous)
                if beat_index == 0:
                    transition.append(FadeIn(current_header))
                    if header is not None:
                        transition.append(FadeOut(header))
                    header = current_header
                self.play(*transition, run_time=1.2)
                span = segment["end"] - segment["start"]
                for index, equation in enumerate(next_content[1:], start=1):
                    # Leave reading time after the final result.
                    reveal_fraction = .82 * index / len(next_content)
                    self.wait_until_frame(segment["start"] + round(span * reveal_fraction))
                    self.play(FadeIn(equation, shift=UP * .12), run_time=.6)
                self.wait_until_frame(segment["end"])
                previous = next_content
        assert next(timing, None) is None
        self.wait(2, frozen_frame=True)
