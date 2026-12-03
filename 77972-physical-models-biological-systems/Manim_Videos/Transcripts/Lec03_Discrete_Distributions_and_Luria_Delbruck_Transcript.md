# 77972 Lecture 03 — Discrete distributions and the Luria–Delbrück fluctuation test

Recording 2026-11-03 · 77972 2026-11-03 שעור א · Session `9c67909c-e195-4f20-8755-b4ee006ad172`

Source: `../Lecture_Summaries/Lec03_Discrete_Distributions_and_Luria_Delbruck.tex`

## 00:00 Bayes and the base rate

Imagine ten thousand people taking the same screening test. In this hypothetical example, ninety have the condition. The test detects ninety-seven percent of those cases, so we expect about eighty-seven true positives. Now look at the far larger group without the condition. Even a false positive rate of just three percent yields about two hundred and ninety-seven false positives. A positive result puts you in the combined group.

To answer the question after the test, divide the true positives by all positives. The probability rises from zero point nine percent to about twenty-three percent. Sensitivity, ninety-seven percent, conditions on having the disease. The posterior conditions on the positive reading. To see why those can differ so much, follow the denominator: it counts positive readings from both groups.

In general, start with a prior for each hypothesis. Multiply by the likelihood of the observed evidence under that hypothesis. Normalize by the sum over hypotheses. In a ratio of posteriors, that common denominator cancels, so you can update odds by multiplying by a likelihood ratio. A zero prior stays zero. And when a parameter is continuous, a density that is flat in one coordinate generally changes under a nonlinear reparameterization, through the Jacobian.

If a second test has the same source of interference as the first, its result may carry much less new information than you expect. You can multiply the two likelihoods only under conditional independence, separately for each hypothesis. Keep one more distinction in mind: the likelihood treats the data as fixed and varies the hypothesis. Maximizing that function gives a best fitting parameter. A posterior also incorporates a prior and normalization.

## 01:53 Covariance, ranks and memory

Suppose each dot is a cell, and its coordinates are readings for two proteins. Subtract each protein's mean across cells. A cell above average in both coordinates contributes a positive product, as does one below average in both. Opposite signs contribute a negative product. Averaging gives covariance. Expanding the centered product yields the mean of the product minus the product of the means. With the same variable in both slots, covariance becomes variance.

Covariance carries the product of the measurement units. Pearson correlation divides by both standard deviations, making it dimensionless when both are positive. Cauchy Schwarz bounds its magnitude by one, with equality for an exact straight line. Independence gives zero covariance. The reverse fails: take minus one, zero, and one equally often and square them. The two outer points cancel in the covariance, even though the square is determined exactly.

Spearman correlation applies Pearson's formula to ranks, giving tied observations their average rank. Here the spacing changes dramatically, yet the order stays the same. Rank correlation captures a monotonic trend and discards absolute spacings. An outlier can shift Pearson's coefficient, and Anscombe's quartet shows how different shapes can share numerical summaries. Inspect the scatter and residuals. A common cause can move both variables, so an intervention or a justified causal model is needed to infer direction.

Now pair the same observable with itself at a time lag. In a stationary process, the covariance depends on the lag, so we can compare pairs at different absolute times. Replacing the ensemble average by one long trace also requires representative sampling, often justified by ergodicity. Divide by the zero lag variance and the curve starts at one. Discrete white noise has zero covariance at nonzero lag. An exponential curve illustrates finite memory, for example velocity persistence before collisions. Its decay time is a model parameter. Trends can imitate memory, and spatial lag gives a correlation length.

## 04:11 Counting independent successes

A Bernoulli trial has two outcomes. Assign one to success and zero to failure. Imagine four independent trials with the same success probability. How many ways can you see two successes? You can put them in the first two places, the last two places, or in any of the other pairs. Exactly six layouts have the right count, and each specific layout has the same probability.

Call the number of trials capital M and the number of successes capital L. One particular layout contributes p for every success and one minus p for every failure. Independence lets us multiply. The binomial coefficient chooses where the successes go, so multiply the probability of one layout by that coefficient. Summing over counts is exactly the binomial expansion of one to the power M, which normalizes the distribution.

The indicator for each trial equals its own square. Its mean is p and its variance is p minus p squared. The count is a sum of indicators, so the mean is the sum of their means. For the variance we also need the cross covariances to vanish, which independence guarantees. As p tends to zero or one the variance vanishes, as expected for an almost deterministic count.

## 05:29 Calibrating fluorescence by partitioning

A detector gives fluorescence intensity, and we want molecule count. The conversion alpha includes optical and detector factors. The Rosenfeld idea uses cell division as an internal calibration. Imagine a mother with ten fluorescent molecules. One division could split them six and four, another five and five. In the idealized symmetric model each molecule goes to either daughter independently with equal probability, and the second daughter's count is whatever remains.

Compare divisions with a fixed mother count. Because every molecule goes somewhere, a gain on one side means an equal loss on the other. That doubles the fluctuation of the difference and multiplies its variance by four. The binomial variance is mother count divided by four, so those factors cancel. Multiplying the difference by alpha multiplies its variance by alpha squared. Replace the mother count by mother fluorescence divided by alpha. The measured variance is alpha times mother fluorescence.

Group many divisions into narrow bins of mother brightness. In each bin estimate the spread of the daughter differences. Plot that standard deviation against the square root of mother brightness. The slope is the square root of alpha, so square it to get the conversion. One daughter pair cannot provide a spread. The calculation assumes negligible synthesis, loss and measurement noise during division. Systematic asymmetry, bleaching and detector errors can change the relationship, so check the model before interpreting the fitted slope.

## 07:07 Many trials and rare events

Hold the expected count at three. Six trials with success probability one half give a compact binomial distribution. Increase the trial count and reduce the chance per trial so the product stays fixed. The center stays in place, but the mass spreads. The variance climbs toward three because the factor one minus p tends to one. The plotted points show the Poisson probabilities for comparison.

For the limit, hold L fixed and substitute lambda over M. The descending factorial from the binomial coefficient, divided by M to the power L, becomes a product of factors approaching one. Split off the failure term to the power M, which tends to the exponential of minus lambda. The leftover failure factor, raised to minus L, approaches one. The exponential series then sums the resulting masses to one.

For the Poisson law, multiplying a mass by L cancels one factorial factor and leaves lambda times the previous mass. Summing gives mean lambda. Multiplying by L times L minus one shifts by two places and gives the second factorial moment, lambda squared. To get variance, add the mean and subtract the squared mean. Only lambda survives. That variance to mean benchmark will help us decide whether independent rare events alone explain the count we observe.

## 08:29 The fluctuation test and jackpot lineages

In nineteen forty-three, Luria and Delbrück faced a timing question. Rare resistant colonies appeared after exposure to a bacterial virus. Did the challenge produce resistance, or did it reveal resistance that had arisen earlier? Both stories can explain the presence of a few colonies. So consider independent cultures with comparable final sizes. Under a homogeneous independent response at exposure, their count variability should be close to the Poisson benchmark. If mutations happen during growth, some cultures can have far more resistant cells than others.

Follow the highlighted branches. An event in generation one of this four generation tree leaves eight descendants. An event in the last generation leaves one. Both starts count as one event. The difference is the number of doublings left before the final count. If an event happens in generation n, there are g minus n doublings remaining. That is the jackpot mechanism. Rare early events can dominate the variability across cultures.

The model starts with n zero founders and assumes synchronous doubling and equal growth of both lineages. In the course convention, mu is a small probability per cell opportunity in generation n, starting at generation one. The expected number of events is that probability times the number of cells at that stage. Approximate these counts by independent Poisson variables. Multiply the event count by its amplification to get the final contribution. This neglects repeated events in already mutant lineages and depletion of susceptible cells. It describes the rare regime with g times mu well below one.

Each successive generation doubles the event opportunities and halves the clone size. Those changes cancel in the mean. Every generation contributes mu times the final population in expectation, then g such contributions add up. Imagine comparing an early event that gives eight descendants with eight times as many chances to produce one late descendant. Their average contributions can match even while their spreads differ. Variance weights clone size twice. That is the mathematical reason the early branches matter so much.

## 10:50 Generating functions and zero-culture inference

Think of the generating function as storing each probability next to its count, which appears as the power of z. At zero, only the constant term survives. At one, all coefficients add to one. Differentiating pulls down the count as a multiplier, and differentiating twice pulls down the count times one less. Evaluating at one from within the domain recovers the corresponding moments when finite. The moment generating function, where finite, uses the exponential of its argument in place of z.

A sum in the exponent becomes a product. Independence then factors the expectation, so the generating function of a sum is the product of the separate functions. For a Poisson count, the weighted series is the exponential series with argument lambda times z. Scaling a count by clone size replaces z with z raised to that size. Multiply the resulting functions over generations, and add their exponents to obtain the generating function of the total count.

The summary completes a variance derivation deferred in the lecture. Write K for the exponent. At one the generating function is one, so its first derivative is K prime. Its second derivative includes the square of K prime and K double prime. In the variance, the squared mean cancels. The remaining terms give lambda times clone size squared, added over generations. One power cancels the growth factor in lambda. The other gives a geometric sum. Divide by g mu N, and the ratio grows large with the number of generations.

Zero final mutants means zero events in every generation in this model, since each event leaves at least one descendant. At z equal to zero all the positive powers vanish. The exponent is minus the sum of the expected event counts, called lambda big. Summing the geometric series gives twice mu times final population minus founder population. The factor of two follows from assigning opportunities to cells in generations one through g. Changing the biological definition to opportunities per division changes the conversion.

Use c independent cultures, and record whether each one is empty of resistant colonies. Let c zero be the number of empty cultures. Their likelihood contributes one factor q apiece. The others contribute one minus q. The number of possible arrangements is constant across parameters. Take logs and differentiate with respect to lambda big. At the maximum, rearranging gives c zero equals c times q. Thus the probability of a zero is fitted by the observed fraction. If every culture is empty the estimate is zero. If none are empty this likelihood has no finite maximum.

In the lecture's illustrative example, five out of twenty cultures are empty. The fitted expected number of events is the natural log of four. With a final population of a billion and a negligible founder count, the rate is about six point nine times ten to the minus ten per cell opportunity per generation. Zero counts estimate event frequency without needing the sizes of the jackpot cultures. The large spread is a separate piece of evidence. It supports mutation before selection against the homogeneous independent induced model. Heterogeneous or correlated alternatives can also produce overdispersion and need separate evidence.
