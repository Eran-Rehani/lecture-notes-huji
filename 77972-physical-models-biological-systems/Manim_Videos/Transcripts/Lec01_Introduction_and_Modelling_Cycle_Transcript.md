# Introduction and hidden HIV turnover — Lecture 1 (13 October 2026)

Course 77972 — Physical Models of Biological Systems. Narrated explainer following
`Lecture_Summaries/Lec00_Introduction.tex` and `Lecture_Summaries/Lec01_Modelling_and_HIV_Dynamics.tex`.
Runtime 16:16 · 1920×1080 · 30 fps · stereo AAC narration.

| Scene | Starts | Content |
| --- | --- | --- |
| Why model living systems? | 00:00 | A level can hide a flow |
| Why model living systems? | 00:00 | Life changes its surroundings |
| Why model living systems? | 00:00 | A cell is an open system |
| What mathematical models give us | 01:55 | From assumptions to consequences |
| What mathematical models give us | 01:55 | Consistency |
| What mathematical models give us | 01:55 | Prediction and intuition |
| What mathematical models give us | 01:55 | Inference |
| Choosing a scale and testing a model | 04:09 | Choose the level of description |
| Choosing a scale and testing a model | 04:09 | Space, noise, and individuals |
| Choosing a scale and testing a model | 04:09 | A pattern can forecast |
| Choosing a scale and testing a model | 04:09 | The modelling cycle |
| The leaky container | 06:11 | Conservation and steady state |
| The leaky container | 06:11 | Why flow depends on the level |
| The leaky container | 06:11 | Solving for the relaxation |
| The leaky container | 06:11 | Same level, different timescale |
| A perturbation reveals HIV turnover | 08:28 | The untreated plateau |
| A perturbation reveals HIV turnover | 08:28 | What the intervention changes |
| A perturbation reveals HIV turnover | 08:28 | What the assay counts |
| A perturbation reveals HIV turnover | 08:28 | Selection and rebound |
| Build and solve the two-population model | 10:54 | Two populations, three flows |
| Build and solve the two-population model | 10:54 | The source runs down |
| Build and solve the two-population model | 10:54 | Make the left side a product |
| Build and solve the two-population model | 10:54 | Integrate and apply the initial condition |
| Build and solve the two-population model | 10:54 | The equal-rate limit |
| Read the curve and revise the model | 13:54 | Why the curve starts flat |
| Read the curve and revise the model | 13:54 | The slow process sets the tail |
| Read the curve and revise the model | 13:54 | One curve, two assignments |
| Read the curve and revise the model | 13:54 | How the model meets the data |

## 00:00 Why model living systems?

### 00:00 A level can hide a flow

Start with something almost too simple to call a model. Here is a tank of water, with a pipe feeding it and a pipe draining it. Watch the waterline. It does not move. If the level is all you can measure, you might conclude that nothing is happening inside. But that conclusion is wrong, and the reason is instructive: a constant level is a statement about a balance, not about stillness. Water can be pouring in and pouring out at exactly the same rate. The level stays fixed while the contents are completely replaced. Keep that picture in mind, because the central example of this lecture is a virus population that looks just as flat, and is just as busy.

### 00:39 Life changes its surroundings

Living systems are never closed. Photosynthetic life, over billions of years, pulled carbon dioxide out of the atmosphere and released oxygen, and in doing so rewrote the conditions for everything that came afterwards. That arrow is not a metaphor: the presence of oxygen changed which metabolisms were possible, which changed the biosphere, which changed the atmosphere again. Biology is a system that edits its own environment and then has to live in the edited version. Any description that treats an organism as a sealed object therefore starts by throwing away one of the most characteristic things about it.

### 01:16 A cell is an open system

So take the smallest living unit and draw a box around it. Matter and free energy flow in; heat and waste flow out. The cell maintains its internal organisation not by avoiding change, but by continuously exchanging with its surroundings. That is entirely consistent with the second law of thermodynamics: the cell is not in equilibrium, it is in a steady state, and it exports the entropy it generates. Notice the language: steady, not static. The internal concentrations can be constant while every molecule in them is being replaced. This is the theme of the lecture, and it is why a flat measurement is never the end of the story.

## 01:55 What mathematical models give us

### 01:55 From assumptions to consequences

Now, what does a mathematical model actually add? At minimum, three things: variables, the processes that change them, and relations between those processes. Write those down and you get something a verbal argument cannot give you: consequences you did not put in by hand. That is the discipline. You state an observation, you commit to assumptions that could be wrong, and then you derive a prediction that is not contained in the observation itself. If the prediction survives a test, the model is useful. It is never proved correct, because agreement only tells you that the assumptions were good enough for this question.

### 02:32 Consistency

Here is consistency in its simplest form. Suppose five units per minute flow in and seven units per minute flow out. Nobody needs a differential equation to see what happens: the amount falls by two units per minute. But writing it as a balance forces you to be explicit about signs, units, and which quantity is conserved, and that habit pays off the moment the bookkeeping gets harder. The equation is not decoration. It is the verbal story, made precise enough that two people cannot quietly disagree about what it means.

### 03:04 Prediction and intuition

Prediction works the same way. If the level rises, the pressure at the bottom rises, so the drain speeds up, so the excess shrinks. That chain is a prediction you can test: disturb the tank and watch how it comes back. And it is also intuition, in the sense that matters for a physicist. Once you see the mechanism, you can anticipate the response to a change you have never tried, without solving anything. A model that only reproduces the data it was fitted to has given you nothing you did not already have.

### 03:34 Inference

The fourth gift is inference, and it is the one that will carry the rest of the lecture. Here are two tanks. From the outside they look identical: same level, same flat behaviour. Inside, one has a trickle passing through it and the other has a torrent. The observation alone cannot tell them apart, because a level constrains the ratio of inflow to outflow, not their size. To learn the size, you must perturb the system and watch how fast it returns. Then the response time reveals the hidden rate. Flat data plus a controlled disturbance equals information.

## 04:09 Choosing a scale and testing a model

### 04:09 Choose the level of description

Which scale should you choose? A molecule, a cell, a population, a community, an ecosystem. The right answer is the coarsest description that still keeps the mechanism controlling what you measure. If you care about binding, you need molecular detail. If you care about a total count, you may not. If you care about competition between species, you need at least two of them. Detail is not free: every extra variable has to be justified by a conclusion that changes when you include it.

### 04:39 Space, noise, and individuals

Three questions decide how much structure you need. Does space matter, or is the system well mixed? Do fluctuations matter, or is the mean enough? Are individuals discrete, or is a density a fair description? At small numbers the third question bites hardest: a population with a positive average growth rate can still go extinct, because extinction is a fluctuation, and a mean cannot fluctuate. Choosing a scale is therefore not a matter of taste. It is a claim about which of these effects you are allowed to ignore.

### 05:11 A pattern can forecast

Data can also guide you without explaining anything. Searches for ice cream rise and fall every year with a regularity you can forecast months ahead, and yet the correlation tells you nothing about why. That is not a failure. A model can be predictive without being mechanistic, and a mechanism can be right without being predictive yet. The danger is confusing the two, and claiming that a fitted seasonal curve has identified a cause. Keep the question separate from the fit.

### 05:39 The modelling cycle

Putting it together gives the modelling cycle. Formulate: choose variables and write the relations. Solve: get consequences, analytically if you can, numerically if you must. Compare with data. Revise: when the comparison fails, ask which assumption failed, not which parameter to tune. Then go around again. The cycle never proves a model; it eliminates versions of it. And the most informative comparison is not between a model and data, but between two models that predict different things where your data are good.

## 06:11 The leaky container

### 06:11 Conservation and steady state

Now make the tank quantitative. In a short time, the change in the amount of water equals the inflow minus the outflow, times the interval. Divide by the interval and you have a rate equation: the rate of change is the difference of two flows. Set the left side to zero and you get the steady state: inflow equals outflow. Two lines of algebra, and the first half of the lecture's puzzle is already visible. A steady state is a condition on the flows, and it says nothing at all about their magnitude.

### 06:41 Why flow depends on the level

Why should the outflow depend on the level? Because the pressure at the bottom of the tank exceeds the pressure at the top by the weight of the column of water above it: rho g h. If the drain conducts in proportion to that pressure difference, then the outflow is proportional to the height. And the volume is the cross-sectional area times the height, so the outflow is proportional to the volume, with a constant kappa that has units of inverse time. This is the crucial structural step: a physical argument turns a vague statement about draining into a linear relation between flow and amount.

### 07:15 Solving for the relaxation

Substitute that into the balance. The rate of change of the volume is the inflow minus kappa times the volume. The steady volume is inflow over kappa. Now define the deviation from steady: u equals W minus W star. The constant cancels and you are left with u dot equals minus kappa u, so the deviation decays. Separate variables, integrate, and the logarithm of the relative deviation is minus kappa t. Exponentiating gives the solution: the volume relaxes exponentially towards the steady value, with a time constant of one over kappa, whatever the initial condition was.

### 07:53 Same level, different timescale

Plot it in natural units and the message is immediate. Measure time in units of one over kappa and volume in units of W star. A tank starting above its steady level decays down; a tank starting below climbs up. Both curves are the same function, reflected. The steady value tells you where the system ends up; the rate constant tells you how fast it gets there, and the two are independent pieces of information. Concretely, an inflow of two millilitres per minute and a steady volume of twenty millilitres give a time constant of ten minutes. Same level, very different turnover.

## 08:28 A perturbation reveals HIV turnover

### 08:28 The untreated plateau

Now the biological case. This is a schematic viral load after infection. It spikes, then settles onto an approximate plateau that can last for years. Clinically that plateau looks like a truce: the virus is present but not growing. The natural reading is that production is slow, or that the immune system has pushed the virus into dormancy. Both readings are wrong. When a potent drug blocks new infections, the measured viral RNA falls by roughly a hundredfold within seven to ten days. A slow process cannot disappear that fast. Something in that plateau was turning over quickly.

### 09:05 What the intervention changes

To see what the drug does and does not touch, follow the viral life cycle. The virus carries RNA, reverse-transcribes it into DNA, and that DNA becomes the template for new RNA and new proteins. Protease then cuts the proteins so that the new particle can mature. Blocking new infections stops the amplification step: no new cells become infected. But cells that are already infected keep transcribing and keep releasing particles. So the drug does not switch the source off. It only prevents the source from renewing itself. Everything that follows rests on that distinction.

### 09:42 What the assay counts

There is also a measurement problem. The assay reports RNA copies per millilitre, which is a concentration, not a count. To turn it into a number of particles you multiply by an effective volume, and the result is proportional to the number of particles in the compartment. That matters because the model tracks numbers, and the data track densities. As long as the volume is fixed, the two move together, and the proportionality constant drops out of ratios. Be explicit about it, though: a hidden proportionality is exactly the kind of assumption that quietly fails when the compartment changes.

### 10:18 Selection and rebound

Two more observations complete the picture. First, the decline is not instantaneous and it is not single-exponential: there is a shoulder, then a fall. Second, if treatment is interrupted, the load rebounds, driven by lineages that were never fully suppressed. Resistance makes that concrete: if a lineage survives the drug independently of another, the chance that both survive is the product of the separate chances, so rare events compound. The model we are about to build is deliberately minimal, but it has to reproduce the shoulder, the fall, and the fact that the source is still running.

## 10:54 Build and solve the two-population model

### 10:54 Two populations, three flows

Here is the minimal model. Two populations: infected cells, N I, and free virus particles, N V. Infected cells produce particles at rate gamma N I. Infected cells die at rate k I N I, and particles are cleared at rate k V N V. Blocking new infections removes the arrow from particles back to cells, which is exactly what the crossed-out feedback says. That is the whole model: two variables, three flows, no spatial structure, no immune response, no mutation. Everything quantitative from here follows from these three arrows.

### 11:31 The source runs down

Solve the easy equation first. With no new infections, the infected-cell population decays exponentially, at its own rate k I. So production of virus is not constant: it is a source that runs down. At the moment of treatment the system was at steady state, so production balanced clearance, which gives beta equals gamma N I zero, which equals k V N V zero. The viral equation is then a decaying source minus a clearance term. Notice the initial condition: at time zero the two terms cancel exactly, so the viral load starts flat. That flat start is the shoulder we saw in the data.

### 12:09 Make the left side a product

To solve the inhomogeneous equation, use an integrating factor. Multiply the equation by mu and ask when the left side becomes a perfect derivative of mu times N V. The answer requires mu dot equals k V mu, so mu is the exponential of k V t. The equation then reads: the derivative of e to the k V t times N V equals beta times e to the k V minus k I, all times t. The right side is now a single exponential, and a single exponential is something we can integrate without guessing.

### 12:42 Integrate and apply the initial condition

Integrate both sides from zero to t. The left side is a total derivative, so it collapses to the value at t minus the value at zero. The right side is an integral of an exponential, which you can do in your head. Rearranging gives the viral load as the sum of two terms: the initial particles decaying away at rate k V, and the production term, which is the difference of two exponentials divided by the difference of the rates. Dividing by the initial load gives a normalized curve that depends only on the ratio of the two rates and on time measured in units of either one.

### 13:17 The equal-rate limit

The formula has a removable singularity when the two rates are equal, and the limit is worth doing because it is the case where the shoulder is most visible. Set k I equal to k V equal to k. The integrating factor becomes e to the k t, and the right side becomes a constant, beta. Integrating gives e to the k t times N V minus N V zero equals beta t. Dividing through gives one plus k t, times e to the minus k t. That curve starts flat, rises to a maximum, and then decays. Even when production and clearance are equally fast, the plateau can hide enormous turnover.

## 13:54 Read the curve and revise the model

### 13:54 Why the curve starts flat

Now read the curve. Near time zero both exponentials are close to one, and their difference is small, so the normalized load stays near one: flat. The first derivative vanishes at the start, by construction, since production balances clearance. The second derivative is negative and equal to minus k I k V. So the initial curvature measures the product of the two rates. That is the geometric content of the shoulder: the curve is not falling because the two rates are fighting each other, and only after the faster process has decayed does the slower one take over.

### 14:30 The slow process sets the tail

On a logarithmic axis the structure becomes a straight line. Whatever the rates, the late tail is governed by the slower of the two processes, so the slope of the log plot tends to minus the minimum of k I and k V. The time constant is one over that rate, and the half-life is the natural logarithm of two divided by it. This is the practical payoff: the slope of a decay curve, measured in days, is a rate constant in inverse days. You do not need to know which population is which in order to read a rate off the tail.

### 15:01 One curve, two assignments

And here is the caution. Take k I equal to one per day and k V equal to two per day. Compute the normalized load at one day: it comes out to about zero point six. Now swap the two rates. The normalized curve is identical, because the formula is symmetric under exchanging them. The same data are consistent with a fast infected-cell turnover and a slow clearance, or the reverse. One curve cannot tell you which. To break the degeneracy you need a second, independent observable, for instance a direct measurement of free virus clearance. This is what identifiability means in practice.

### 15:38 How the model meets the data

Finally, compare with data honestly. Plot the model curve, overlay the observations, and look at the residuals, the differences between measured and predicted. A good fit is not a scatter of residuals: it is residuals with no structure. Here the shoulder is captured but the tail is too shallow, which tells you that a process is missing, not that a parameter is slightly off. That is the revision step of the cycle, and it is where the model earns its keep. Formulate, solve, compare, revise. Agreement supports usefulness; disagreement tells you where to look next.

## Source and method

- Notation and derivations follow the course summaries for Chapter 0 and Chapter 1; the
  HIV model is the minimal two-population model of Perelson and co-workers.
- Narration synthesised with edge-tts (en-US-AndrewNeural, −4 % rate); every beat boundary
  is measured from the audio, so animation cues are locked to the spoken sentence.
- Figures are schematic and labelled as such; numerical values (2 mL/min, 20 mL, 10 min;
  k_I = 1/day, k_V = 2/day) are the worked examples from the notes.
