"""77972, 15 December 2026. Based on Lec08 course summary."""
import json
import math
from pathlib import Path
from manim import *

HERE = Path(__file__).resolve().parent
BG, BLUE, GOLD, GREEN, RED, GRAY = "#1c1c1c", "#3b82f6", "#fbbf24", "#22c55e", "#ef4444", "#9ca3af"

# Each beat has a visual cue, progressively disclosed equations, and narration.
STORY = [
("Random births and deaths", [
("thinning", [r"10\,\mathrm{min}^{-1}\times 0.3=3\,\mathrm{min}^{-1}"], """Imagine a bacterium making ten proteins per minute on average. Each protein independently has a thirty percent chance of being fluorescent. The dots on the timeline are individual births. Yellow dots are the visible ones. In a tiny time interval, the probability of a visible birth is the probability of a birth times point three. Independent marking preserves independent increments, so the visible events form another Poisson process, at three per minute. If the original events were evenly spaced, however, the visible gaps would be multiples of that fixed spacing. Random marking alone cannot turn a clock into a Poisson process."""),
("birthdeath", [r"\ell\to\ell+1:\ \beta_s,\qquad \ell\to\ell-1:\ k_\phi\ell"], """Now count RNA inside a cell. At three molecules, there are three independent opportunities for clearance. If one molecule has hazard k phi per minute, three have total hazard three times k phi. The synthesis rate beta s is constant, whatever the current count. Each event changes the count by one. At zero there is no possible death. Both rate constants have units of inverse time because molecule counts are dimensionless. Our model assumes independent exponential lifetimes and homogeneous Poisson synthesis. What happens to the total removal rate when the count doubles? It doubles as well."""),
("neighbors", [r"\dot P_\ell=\beta_sP_{\ell-1}+k_\phi(\ell+1)P_{\ell+1}",r"\hspace{1cm}-(\beta_s+k_\phi\ell)P_\ell"], """Imagine an ensemble of cells, divided according to their RNA counts. To find how the probability of count ell changes, follow the arrows into and out of that count. Births from ell minus one enter from the left. Deaths from ell plus one enter from the right, with ell plus one opportunities. The cells currently in the middle leave through either reaction. Their total departure rate is beta s plus k phi times ell. Subtract both exits. Over a short interval the probability of staying is one minus this total rate times the interval, to first order. At zero we set the probability at minus one to zero."""),
("mean", [r"\dot m=\sum_{j\ge0}\beta_sP_j-\sum_{j\ge1}k_\phi jP_j=\beta_s-k_\phi m",r"m(t)=\mu+[m(0)-\mu]e^{-k_\phi t},\quad \mu=\beta_s/k_\phi"], """We can obtain the mean without solving every probability. Multiply by the count and sum. A birth contributes plus one, regardless of the original count. A death contributes minus one, multiplied by its rate. The first sum is beta s because probabilities normalize to one, and the second is k phi times the mean. Linear removal makes this equation exact even at low abundance. Starting empty, the smooth mean rises initially with slope beta s and approaches mu, the ratio of synthesis to removal. After one lifetime, one over k phi, the remaining distance to the plateau is one over e of its original value."""),
("trajectory", [r"k_\phi\to0:\quad m(t)\to m(0)+\beta_st"], """The smooth blue curve represents the average over many cells. The yellow staircase represents one possible individual history. A molecule count cannot increase continuously through fractional values. At the plateau, births and deaths still occur, with random fluctuations around the mean. Predict what happens if clearance disappears altogether. Pause and think about the balance of the two fluxes. In that limit the mean rises linearly, since each birth remains forever and no finite stationary population exists. Even when the mean is stationary, it tells us nothing by itself about how dispersed the counts are."""),
]),
("Stationary and transient distributions", [
("neighbors", [r"J_\ell=\beta_sP_\ell-k_\phi(\ell+1)P_{\ell+1}",r"\dot P_\ell=J_{\ell-1}-J_\ell"], """Instead of tracking the mean, focus on the probability flowing across one link of the count ladder. Rightward flow comes from cells with ell molecules making another one. Leftward flow comes from ell plus one molecules losing one. Define their difference as J ell. The probability of the middle count grows when more current enters from the left than leaves to the right. At stationarity every link has the same current. At the left boundary, there are no negative counts and hence no incoming current. The common current must be zero across the entire ladder."""),
("poisson", [r"\frac{P^*_{\ell+1}}{P^*_\ell}=\frac{\mu}{\ell+1}",r"P^*_\ell=P^*_0\frac{\mu^\ell}{\ell!}",r"P^*_0=e^{-\mu},\qquad P^*_\ell=e^{-\mu}\frac{\mu^\ell}{\ell!}"], """Zero current means neighboring fluxes balance. Divide to get the ratio of adjacent probabilities. The ratio from zero to one is mu. From one to two it is mu divided by two. Keep multiplying and the denominators form a factorial. The probabilities must sum to one, and the sum of mu to the ell divided by ell factorial is e to the mu. So the probability of zero must be e to the minus mu. The result is a Poisson population. Each bar is the probability of an integer count, and the area in the discrete sense, the sum of the bar heights, is one."""),
("poisson", [r"\mathbb E[\ell]=\operatorname{Var}(\ell)=\mu",r"\frac{\sigma}{m}=\frac{1}{\sqrt\mu}"], """For this distribution the variance equals the mean. With mean four, the standard deviation is two molecules, or half the mean. With mean one hundred, it is ten molecules, or one tenth of the mean. Relative fluctuations become smaller as abundance grows. This is why deterministic descriptions often work better at large copy numbers. There is an important distinction between the stationary distribution of this count and thermodynamic equilibrium of the underlying chemistry. Synthesis consumes resources while clearance removes RNA. Balanced probability currents on a one dimensional count ladder do not establish equilibrium of the chemical network."""),
("survival", [r"\Pr(\text{survival from }s\text{ to }t)=e^{-k_\phi(t-s)}",r"\int_0^t\beta_s e^{-k_\phi(t-s)}\,ds=\mu(1-e^{-k_\phi t})"], """Return to a cell that starts empty. Births occur throughout the interval from zero to t. Earlier molecules have had longer to disappear. A molecule born at time s has an exponential survival probability, determined by the difference t minus s. Independent survival thins the original Poisson stream, but now the marking probability depends on birth time. Add the expected survivors in all the little time intervals. The integral gives mu times one minus the exponential. Independently retained Poisson arrivals are still Poisson; therefore the transient count from an empty initial state has exactly this parameter."""),
("zero", [r"P_0(t)=\exp[-\mu(1-e^{-k_\phi t})]",r"\left.\frac{d}{dt}\ln P_0(t)\right|_{t=0}=-\beta_s"], """If we started with a fixed nonzero count, each original molecule survives independently with probability e to the minus k phi t. Add a binomial count of survivors to the Poisson count of new survivors. At time zero all originals survive; eventually their contribution disappears. Starting empty makes the zero fraction especially easy to calculate. It begins at one and decreases to e to the minus mu. Take its natural logarithm and differentiate at zero. The slope is minus beta s. This is a prediction that tests the mechanism independently of the mean. How would a cell population with prolonged silence violate it?"""),
]),
("What the fluorescence experiment reveals", [
("reporter", [], """Golding and colleagues followed RNA production in individual E coli cells. DNA stores the sequence, transcription makes RNA, and translation uses messenger RNA to make proteins. Reverse transcription can copy RNA back into DNA. Here the experiment is concerned with RNA. Repeated binding sites engineered into the RNA recruit fluorescent MS2 fusion proteins. A transcript therefore produces a bright signal that can be observed through a microscope. The observable is light intensity, and the RNA count is inferred. The reporter can affect the stability of the RNA, so the measured clearance rate need not equal the lifetime of native transcripts."""),
("histogram", [r"\Delta I\approx\text{signal per transcript}"], """Suppose one transcript contributes a characteristic amount of fluorescence. Two transcripts contribute roughly twice that intensity. Three contribute roughly three times. A histogram of intensities then shows peaks whose centers are approximately evenly spaced. Their spacing calibrates the conversion from brightness to molecule number. Each peak has a width because the measured signal fluctuates. The peak positions are intensity values, while the inferred count is integer valued. A drop in a live trace can also reflect division, when RNA is partitioned between daughters. A continuous effective clearance rate represents average loss without representing that discrete event."""),
("meanfit", [r"\beta_s\simeq0.15\,\mathrm{min}^{-1},\quad k_\phi\simeq0.014\,\mathrm{min}^{-1}",r"\mu\simeq10.7"], """After induction the observed mean rises and appears to fit the ordinary immigration death curve. Apparent synthesis is about point one five per minute, and apparent clearance point zero one four per minute. Their ratio is about ten point seven transcripts, and the relaxation time is about seventy one minutes. If we looked only at the mean we might conclude that transcription proceeds at a constant Poisson rate. Yet two quite different reaction mechanisms can share that mean. We need a second observable capable of distinguishing them. The experiment provides the distribution across cells and the time histories of individual cells."""),
("cells", [r"F=\frac{\operatorname{Var}(\ell)}{m},\quad F_{\rm Poisson}=1",r"F_{\rm measured}\approx5,\qquad \frac{\sigma}{m}=\sqrt{F/m}"], """Compare two illustrative ensembles, each with the same total RNA and the same number of cells. In the first, counts cluster around the mean. In the second, some cells are silent and others have many transcripts. The second ensemble has higher variance. The Fano factor divides variance by mean count, and a Poisson distribution has factor one. The measured factor was about five. At the same mean, this implies a relative standard deviation larger by the square root of five. In addition, the observed zero fraction initially fell much more slowly than predicted by the mean fit. Both observations suggest intermittent activity."""),
("burst", [], """Look at the staircase of RNA production. Long stretches with no new transcripts alternate with periods of rapid births. Imagine two cells that both currently contain zero RNA. The first may have an inactive promoter; the second may have an active promoter that has just begun to produce. The counts agree, yet the chances of a birth in the next minute differ. A model based only on count discards information needed to predict the next event. We need another internal variable. Before writing that model, ask yourself whether a smooth mean alone could reveal the distinction between those two cells."""),
]),
("The switching promoter", [
("switch", [r"G\in\{0,1\},\quad a=\beta_{\rm start},\quad b=\beta_{\rm stop}",r"\text{synthesis }rG,\qquad\text{clearance }k_\phi\ell"], """Think of a promoter as switching between two molecular configurations. Off is G equal to zero; on is G equal to one. The activation hazard a gives the probability per unit time of switching on. The deactivation hazard b gives the probability per unit time of switching off. While active, transcription creates RNA at rate r. While inactive, the synthesis rate is zero. Existing RNA can disappear in either state. We describe the joint state by promoter activity and molecule count. With constant hazards under fixed conditions, this is a Markov model. The switch is a stochastic molecular configuration, rather than a timer that runs for a predetermined period."""),
("switch", [r"\dot P_{g,\ell}=rg(P_{g,\ell-1}-P_{g,\ell})",r"+k_\phi[(\ell+1)P_{g,\ell+1}-\ell P_{g,\ell}]",r"+\begin{cases}bP_{1,\ell}-aP_{0,\ell},&g=0\\aP_{0,\ell}-bP_{1,\ell},&g=1\end{cases}"], """There are now two ladders of count states, one for each promoter configuration. Within each ladder, synthesis and clearance are gain and loss terms just as before, except that synthesis is multiplied by G. Vertical transitions change the promoter while keeping the count fixed. At the inactive state we gain probability from active cells switching off, and lose probability from inactive cells switching on. At the active state the signs reverse. If we sum the two equations, the switching terms cancel. But the marginal synthesis term involves the probability of being active at the given count. Knowing the marginal count distribution alone is therefore insufficient."""),
("dwell", [r"\dot S=-aS,\quad S(0)=1,\quad S(t)=e^{-at}",r"\langle T_{\rm off}\rangle=1/a,\quad \langle T_{\rm on}\rangle=1/b"], """Imagine an inactive promoter that has stayed quiet for twenty minutes. Is it now closer to activation? With a constant hazard, no. Among episodes that have survived to time t, a fraction a times the next small interval ends during that interval. This leads to a differential equation for survival and its exponential solution. Integrating survival gives the mean duration, one over a. The same argument gives one over b for an active episode. The exponential curve has a long tail. A fixed delay would instead have survival equal to one until a sharp cutoff. Conditional remaining waiting time in our exponential model is independent of age."""),
("semilog", [r"\ln S_{\rm off}(t)=-at,\qquad \ln S_{\rm on}(t)=-bt"], """To estimate a hazard, measure episode durations and plot the natural logarithm of the fraction still continuing against time. A constant hazard produces a straight line whose slope is minus the hazard. A steeper line means shorter episodes. The lecture reports approximately thirty seven minutes for inactive episodes and six minutes for active episodes. That suggests a of about point zero two seven per minute and b of about point one six seven per minute. A promoter can still stay inactive for much longer than thirty seven minutes. The reported values are means over random episodes. A straight survival plot is evidence compatible with constant hazards."""),
]),
("Mean, noise, and burst size", [
("switch", [r"a(1-p)=bp,\quad \lambda=a+b,\quad p=\frac{a}{\lambda}",r"\dot m=rp-k_\phi m,\quad m^*=\frac{rp}{k_\phi}"], """Pick a promoter at a random time in a stationary population. The active fraction p is determined by the balance of switching fluxes. Activation occurs in the fraction one minus p, and deactivation in fraction p. Equate the two and solve for p, which is a divided by the sum of a and b. Call that sum lambda. The average production rate is r times p. Our mean equation is therefore identical to the constant synthesis model if that model uses beta s equal to r p. The joint process can have the very same mean despite having correlated production events."""),
("moment", [r"u=\mathbb E[G\ell],\quad \dot u=rp+am-(k_\phi+\lambda)u",r"\operatorname{Cov}(G,\ell)=u-pm^*=\frac{rp(1-p)}{k_\phi+\lambda}"], """To calculate the extra noise, we need to know whether active cells tend to have more RNA. The mixed moment u averages G times ell. When the promoter is active, a birth increases this product by one. Clearance decreases it by G, and its contribution is minus k phi u. Switching on adds the existing count, giving a times m minus u; switching off removes it, giving minus b u. Solve the displayed stationary equation for u, then subtract p times the stationary mean. The covariance is positive because production episodes leave a memory in the molecule count until RNA is cleared."""),
("moment", [r"\Delta\ell^2_{\rm birth}=2\ell+1,\quad\Delta\ell^2_{\rm death}=-2\ell+1",r"0=2ru+rp-2k_\phi\mathbb E[\ell^2]+k_\phi m^*",r"\operatorname{Var}(\ell)=m^*+\frac{r}{k_\phi}\operatorname{Cov}(G,\ell)"], """The second moment follows from changes in the square of the count. A birth changes ell squared to ell plus one squared, an increment of two ell plus one. A death changes it to ell minus one squared, an increment of minus two ell plus one. Multiply each increment by its event rate and average. Births give two r u plus r p. Deaths give minus two k phi times the second moment plus k phi times the mean. Set the result to zero and solve. Subtract the square of the stationary mean. We recover the ordinary Poisson variance plus an extra term proportional to the promoter count covariance."""),
("fano", [r"F=1+\frac{rb}{\lambda(k_\phi+\lambda)}",r"\lambda\to\infty\ (p,r\text{ fixed}):\ F\to1"], """Divide by the mean and substitute the covariance to find the Fano factor. There is a baseline of one and an excess due to promoter switching. To explore the limit, hold active fraction and active synthesis rate fixed, and increase a and b together. Faster switching makes the production rate effectively averaged over the promoter states before the RNA count responds. Watch the excess noise shrink continuously toward zero. If b is zero and a positive, the promoter eventually stays active and the model also reduces to constant synthesis. In the opposite regime, prolonged episodes give a larger spread in counts at the same average activity."""),
("burst", [r"\mathbb E[\text{yield per on episode}]=r/b",r"5/37\approx0.135,\quad 5/43\approx0.116\ \mathrm{min}^{-1}"], """During one active episode, the number of transcripts depends on two random quantities: the duration and the Poisson births within it. Conditional on duration T, the mean yield is r times T. Averaging over the exponential duration gives r over b. An effective five transcripts per episode and thirty seven minutes off gives a coarse rate of about point one three five per minute, near the fitted point one five. Including the six minutes on gives five divided by forty three, about point one one six. These are approximate experimental cross checks. A Fano factor of five does not uniquely establish five transcripts per burst. Only when b dominates a and clearance does F approach one plus r over b."""),
("zero", [r"a\approx1/37\simeq0.027\,\mathrm{min}^{-1}",r"\text{fitted early log-zero slope}\approx-0.028\,\mathrm{min}^{-1}"], """The fitted early slope of the log zero count fraction has magnitude about point zero two eight per minute. This is close to the activation hazard inferred from inactive episodes. When production is rapid after activation, the silent fraction approximates the fraction that has not switched on. But imagine an initially empty inactive cell at the literal instant of induction. To observe RNA, it must first activate and then produce a molecule. Two events are necessary, so the probability of producing RNA is second order in a very short interval. The literal initial slope is zero for finite r. The fitted slope probes activation only over a suitable time range."""),
]),
("Binding and negative feedback", [
("feedback", [], """A centrifugal governor illustrates the sign of negative feedback. As rotation speeds up, the governor acts to reduce the drive. In gene regulation, a protein can repress the gene that produces it. When the protein concentration is low, production can be strong. As concentration grows, the protein binds to the DNA operator and inhibits further transcription. The mechanical analogy describes the direction of feedback, while the DNA operator occupies random molecular states. Lac I is an example of a repressor. IPTG binds the repressor and alters its ability to bind the operator, allowing a small molecule to control expression, including that of a linked reporter."""),
("response", [r"\dot x=s-\gamma x,\qquad x^*=s/\gamma",r"x(t)=x^*+(x(0)-x^*)e^{-\gamma t}"], """Suppose a cell produces a protein at constant concentration rate s while removal is proportional to concentration x. Gamma includes effective dilution when cells grow. The initial slope from zero is s. Doubling s doubles that slope, but also doubles the plateau. Both curves reach the same fraction of their plateaus in one over gamma. Pause and predict whether simply doubling the drive makes the fractional response twice as fast. It does not. To allow a strong initial drive and a modest final concentration, we can make synthesis decrease as the gene product accumulates. Negative autoregulation implements precisely that dependence."""),
("binding", [r"\dot q=k_{\rm on}c(1-q)-\beta_{\rm off}q",r"q(t)=q^*+[q(0)-q^*]e^{-(k_{\rm on}c+\beta_{\rm off})t}"], """Hold the free repressor concentration c fixed. One operator can be unbound or bound. For binding to happen, a repressor must encounter an unbound site. The binding hazard is k on times c, where k on has units inverse concentration per time. Unbinding has hazard beta off, measured in inverse time. If q is the probability of being bound, gain comes from the unbound fraction one minus q. Loss comes from the bound fraction q. Solving this linear differential equation gives exponential relaxation toward equilibrium occupancy, with rate k on times c plus beta off. This describes one site and a fixed reservoir of free repressor."""),
("occupancy", [r"K_d=\frac{\beta_{\rm off}}{k_{\rm on}},\quad q^*=\frac{c}{K_d+c}",r"1-q^*=\frac{1}{1+c/K_d}"], """At stationary occupancy, set the binding gain equal to unbinding loss. Rearrange to get the bound fraction c divided by c plus K d. The dissociation concentration K d is beta off divided by k on, with units of concentration. The complementary unbound fraction is one divided by one plus c over K d. Move along the curves as concentration rises. At zero concentration the site is unbound. At c equal to K d the two probabilities are equal. At very high concentration the site is almost always bound. Notice that these curves describe probabilities of a binary site across time or an ensemble, even though the site itself is never half bound."""),
("occupancy", [r"s(c)=\frac{s_{\max}}{1+c/K_d}",r"c\gg K_d:\quad s(c)\sim s_{\max}K_d/c"], """When binding equilibrates quickly compared with changes in protein concentration, average production over the two operator states. If the bound state fully blocks transcription, multiply the maximal production rate by the unbound fraction. This is a decreasing Hill function of order one. If the product represses its own gene, c grows with the concentration of that product. Predict production when c equals K d. It is half maximal. For very high concentration it decays inversely with c. Appreciable leak would leave some production even at saturation. Slow binding requires an explicit operator state. The quantitative comparison of response times was deferred in the lecture."""),
("cells", [r"m\ \longrightarrow\ (F,P_0,S(t))",r"\text{promoter switching}\ \longrightarrow\ \text{autorepression}"], """We end with three ways to test a physical model of transcription. First, mean counts constrain average synthesis and clearance fluxes. Second, variance, zero fractions and dwell times probe how production is distributed across cells and time. Third, molecular binding provides a mechanism that can change the active fraction in response to protein concentration. For an exam, start the stationary recursion at zero, check which variables make the state Markov, and use the unbound fraction when binding blocks synthesis. Check the dimensions of every rate and the limiting behavior of every curve. Those simple checks connect the mathematics to the biology."""),
]),
]


def heading(title):
    group = VGroup(Text("77972  /  15 DECEMBER 2026", font_size=20, color=GRAY),
                   Text(title, font_size=43)).arrange(DOWN, aligned_edge=LEFT, buff=.12)
    return group.to_corner(UL, buff=.35)


def label(text, color=GRAY):
    return Text(text, font_size=24, color=color)


def states(names, forward, backward):
    nodes = VGroup(*[VGroup(RoundedRectangle(width=2.4, height=.85, corner_radius=.16, color=BLUE),
                           label(n, WHITE)) for n in names]).arrange(RIGHT, buff=1.55)
    links = VGroup()
    for index, (left, right) in enumerate(zip(nodes, nodes[1:])):
        for offset, start, end, rate in [(UP*.18,left,right,forward),(DOWN*.18,right,left,backward)]:
            arrow = Arrow(start.get_edge_center(RIGHT if start is left else LEFT)+offset,
                          end.get_edge_center(LEFT if end is right else RIGHT)+offset, buff=.12, color=GOLD if start is left else GREEN)
            tag = MathTex(rate[index] if isinstance(rate, tuple) else rate, font_size=28).next_to(arrow, UP if start is left else DOWN, buff=.06)
            links.add(arrow, tag)
    return VGroup(nodes, links)


def graph(xrange, yrange, xlabel, ylabel):
    axes = Axes(x_range=xrange, y_range=yrange, x_length=7.5, y_length=2.75,
                tips=False, axis_config={"include_numbers":True,"font_size":22})
    return axes, VGroup(axes, label(xlabel).next_to(axes, DOWN, buff=.12),
                        label(ylabel).rotate(PI/2).next_to(axes, LEFT, buff=.18))


def step(axes, values, color):
    pts = [axes.c2p(0,values[0])]
    for i in range(1,len(values)):
        pts += [axes.c2p(i,values[i-1]), axes.c2p(i,values[i])]
    return VMobject(color=color, stroke_width=4).set_points_as_corners(pts)


def cell(count):
    outline = RoundedRectangle(width=1.52,height=.94,corner_radius=.42,color=BLUE,stroke_width=2)
    dots = VGroup(*[Dot(np.array([(i%5-2)*.23,(i//5-.5)*.24,0]),radius=.075,color=GOLD) for i in range(count)])
    return VGroup(outline,dots)


def visual(cue):
    sweep = None
    if cue == "thinning":
        times = [0,.23,.65,1.5,1.72,2.8,3.2,3.45,4.2,5.6,5.95,6.5,7.4,7.5,8.9]
        row = VGroup(Line(LEFT*5,RIGHT*5,color=GRAY), *[Dot([t-4.5,0,0],color=GOLD if i in (2,4,9,13) else BLUE) for i,t in enumerate(times)])
        selected = VGroup(Line(LEFT*5,RIGHT*5,color=GRAY), *[Dot([times[i]-4.5,0,0],color=GOLD) for i in (2,4,9,13)])
        return VGroup(VGroup(label("All births"),row).arrange(DOWN),VGroup(label("Fluorescent births",GOLD),selected).arrange(DOWN)).arrange(DOWN,buff=.65), sweep
    if cue in ("birthdeath","neighbors"):
        return states(["2 RNA","3 RNA","4 RNA"],r"\beta_s",(r"3k_\phi",r"4k_\phi")) if cue=="birthdeath" else states(["count ℓ−1","count ℓ","count ℓ+1"],r"\beta_s",(r"k_\phi\ell",r"k_\phi(\ell+1)")), sweep
    if cue in ("switch","binding"):
        return states(["Off","On"],"a","b") if cue=="switch" else states(["Unbound","Bound"],r"k_{\rm on}c",r"\beta_{\rm off}"), sweep
    if cue=="cells":
        rows=VGroup()
        for title, counts in [("Similar counts",[3,4,5,4,3,5]),("Intermittent production",[0,0,0,8,7,9])]:
            rows.add(VGroup(label(title),VGroup(*[cell(i) for i in counts]).arrange(RIGHT,buff=.18)).arrange(DOWN,buff=.12))
        return rows.arrange(DOWN,buff=.35),sweep
    if cue=="reporter":
        strand=Line(LEFT*4,RIGHT*4,color=BLUE,stroke_width=8)
        proteins=VGroup(*[Circle(radius=.19,color=GREEN,fill_opacity=.8).move_to([x,.32,0]) for x in np.linspace(-3.7,3.7,9)])
        return VGroup(label("MS2 fluorescent proteins",GREEN),VGroup(strand,proteins),label("RNA with repeated binding sites",BLUE)).arrange(DOWN,buff=.2),sweep
    if cue=="feedback":
        nodes=VGroup(*[VGroup(RoundedRectangle(width=2.7,height=.85,color=BLUE),label(n,WHITE)) for n in ("Gene","RNA","Repressor")]).arrange(RIGHT,buff=.65)
        arrows=VGroup(*[Arrow(a.get_right(),b.get_left(),buff=.08,color=GREEN) for a,b in zip(nodes,nodes[1:])])
        path=VMobject(color=RED,stroke_width=4).set_points_as_corners([nodes[2].get_bottom(),nodes[2].get_bottom()+DOWN*.65,nodes[0].get_bottom()+DOWN*.65,nodes[0].get_bottom()+DOWN*.13])
        cap=Line(nodes[0].get_bottom()+DOWN*.13+LEFT*.2,nodes[0].get_bottom()+DOWN*.13+RIGHT*.2,color=RED,stroke_width=5)
        return VGroup(nodes, arrows, path, cap,label("Repression",RED).next_to(path,DOWN)),sweep
    if cue=="histogram":
        axes,g=graph([0,6,1],[0,1.2,.4],"Fluorescence intensity (arbitrary units)","Density")
        curve=axes.plot(lambda x:sum(math.exp(-((x-i)/.16)**2/2)*h for i,h in [(1,.6),(2,1),(3,.8),(4,.45),(5,.2)]),color=GREEN)
        g.add(curve)
    elif cue=="poisson":
        axes,g=graph([0,12,2],[0,.3,.1],"RNA count ℓ","Probability")
        bars=VGroup(*[Line(axes.c2p(i,0),axes.c2p(i,math.exp(-4)*4**i/math.factorial(i)),stroke_width=12,color=BLUE) for i in range(13)])
        g.add(bars)
    elif cue=="meanfit":
        axes,g=graph([0,300,60],[0,12,2],"Time (min)","Mean RNA count")
        g.add(axes.plot(lambda t:(.15/.014)*(1-math.exp(-.014*t)),color=BLUE),label("Mean-fit prediction",BLUE).next_to(axes,UP))
    elif cue in ("mean","trajectory","response"):
        axes,g=graph([0,10,2],[0,8,2],"Time (scaled)","Mean / count")
        curve=axes.plot(lambda t:4*(1-math.exp(-t/2)),color=BLUE)
        g.add(curve,label("Mean",BLUE).next_to(curve.get_end(),UP))
        if cue=="trajectory":
            g.add(step(axes,[0,1,0,3,5,4,3,6,4,2,5],GOLD),label("One cell (schematic)",GOLD).next_to(axes,UP))
        if cue=="response":
            g.add(axes.plot(lambda t:8*(1-math.exp(-t/2)),color=GREEN),label("Twice the synthesis",GREEN).next_to(axes,UP))
    elif cue=="burst":
        axes,g=graph([0,12,2],[0,8,2],"Time (schematic)","RNA count")
        g.add(step(axes,[0,0,0,0,2,5,5,4,4,4,6,7,6],GOLD))
    elif cue in ("dwell","survival","zero"):
        axes,g=graph([0,6,1],[0,1,.25],"Time (scaled)","Probability")
        curve=axes.plot(lambda t:math.exp(-t) if cue!="zero" else math.exp(-3*(1-math.exp(-t))),color=BLUE)
        g.add(curve)
        if cue=="dwell": g.add(step(axes,[1,1,1,0,0,0,0],RED),label("Fixed delay",RED).next_to(axes,UP))
    elif cue=="semilog":
        axes,g=graph([0,40,10],[-7,0,2],"Time (min)","ln survival")
        g.add(axes.plot(lambda t:-t/37,color=BLUE),axes.plot(lambda t:-t/6,color=GREEN),
              label("Off (blue) / on (green)").next_to(axes,UP))
    elif cue=="fano":
        axes,g=graph([0,6,1],[0,6,2],"Switching rate λ (scaled)","Fano factor")
        curve=axes.plot(lambda x:1+4/(1+x),color=GOLD)
        g.add(curve)
        sweep=curve
    elif cue=="occupancy":
        axes,g=graph([0,6,1],[0,1,.25],"Free repressor c / Kd","Fraction")
        curve=axes.plot(lambda x:1/(1+x),color=GREEN)
        g.add(curve,axes.plot(lambda x:x/(1+x),color=BLUE),
              label("Bound (blue) / unbound (green)").next_to(axes,UP))
        sweep=curve
    elif cue=="moment":
        return VGroup(states(["Off","On"],"a","b"),VGroup(label("RNA count and promoter activity are correlated",GOLD),cell(2),cell(8)).arrange(RIGHT,buff=.35)).arrange(DOWN,buff=.3),sweep
    else:
        raise ValueError(cue)
    return g,sweep


def composition(cue,equations):
    diagram,sweep=visual(cue)
    formulas=VGroup(*[MathTex(eq,font_size=38,color=WHITE if i<len(equations)-1 else GOLD) for i,eq in enumerate(equations)])
    if len(formulas): formulas.arrange(DOWN,buff=.25)
    group=VGroup(diagram,formulas).arrange(DOWN,buff=.35)
    if group.width>12.8: group.scale_to_fit_width(12.8)
    if group.height>5.65: group.scale_to_fit_height(5.65)
    group.move_to([0,-.55,0])
    return diagram,formulas,sweep


class Lecture08(Scene):
    def hold_to(self,target):
        remaining=target-round(self.renderer.time*30)
        assert remaining>=0, (target,self.renderer.time)
        if remaining: self.wait((remaining+1e-7)/30,frozen_frame=True)
        assert round(self.renderer.time*30)==target

    def construct(self):
        self.camera.background_color=BG
        assert config.frame_rate==30
        timing=iter(json.loads((HERE/"lec08_timing.json").read_text()))
        start=0
        header=None
        body=None
        for title,beats in STORY:
            self.next_section(title)
            if header: self.remove(header)
            header=heading(title)
            self.add(header)
            for cue,equations,_ in beats:
                frames=next(timing)
                if body: self.remove(body)
                diagram,formulas,sweep=composition(cue,equations)
                self.play(LaggedStartMap(FadeIn,diagram,lag_ratio=.12),run_time=1)
                for i,formula in enumerate(formulas):
                    self.hold_to(start+round(frames*(i+1)/(len(formulas)+1)))
                    self.play(FadeIn(formula,shift=UP*.12),run_time=.7)
                if sweep is not None:
                    self.hold_to(start+round(frames*.82))
                    marker=Dot(sweep.get_start(),color=GOLD,radius=.09)
                    self.add(marker)
                    self.play(MoveAlongPath(marker,sweep),run_time=2)
                    self.remove(marker)
                start+=frames
                self.hold_to(start)
                self.remove(*diagram,*formulas)
                body=VGroup(diagram,formulas)
                self.add(body)
                print(f"StrictSync {start} frames",flush=True)
        assert next(timing,None) is None
        self.wait(2)


class Lecture08Keyframe(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(heading("Promoter switching and excess noise"))
        diagram,formulas,_=composition("fano",[r"F=1+\frac{rb}{\lambda(k_\phi+\lambda)}",r"\lambda\to\infty:\quad F\to1"])
        self.add(diagram,formulas)
