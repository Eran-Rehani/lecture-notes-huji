# 77972 — Spontaneous Mutation Rates and Diversity Measures

Recording 2026-11-10 · 77972 2026-11-10 שעור א · Session `6703d99d-7730-45e4-ae1d-b4f500680b81`

Source: [LaTeX lecture summary](../Lecture_Summaries/Lec04_Mutation_Rates_and_Diversity.tex)

## 00:00 When did resistance appear?

Imagine eight bacterial family histories, all beginning the same way. At the end, a challenge reveals which cells carry a heritable resistance trait. Some histories leave no survivors. Some leave a few. One leaves a large cluster. Was resistance produced by the challenge itself, or did it arise earlier and become visible only at the end? The Luria Delbruck fluctuation test answers by comparing how much the outcomes vary across independent cultures.

Follow the two family trees. In the upper tree, a change occurs as soon as the first daughter appears. Each descendant of that daughter inherits the change, so four marked cells appear at the right edge. In the lower tree the change occurs at the final split, and there is just one marked cell. Each tree contains one mutation event. The four to one difference in the final count comes entirely from the time available for the clone to grow.

The model starts with one cell and doubles synchronously, without deaths. Capital G is the final generation. At generation g, the previous generation supplies two to the g minus one division opportunities. Each division has a small probability mu of producing a resistant daughter. We approximate the number of events there, N sub g, by an independent Poisson variable with mean lambda sub g. Each event contributes a sub g final descendants. Capital M counts events. Capital X counts their descendants.

The opportunities form a geometric series starting at one. Its sum is final population minus one. Multiplying by mu gives capital lambda, the mean number of events. The notes also record a per-cell convention that counts cells after the split, with initial population N zero. Each split gives twice as many daughters as divisions, so for the same event mean the per-cell coefficient is half the per-division coefficient. Keep one convention throughout. The independent Poisson approximation ignores overlapping clones, repeat mutations, and susceptible depletion.

## 02:17 Generating functions and jackpots

Think of a generating function as a shelf of probabilities, with shelf number x marked by the power s to the x. The mutant count is a sum of clone sizes, so inside the expectation, the power turns into a product. For one generation, put t equal to s raised to the clone size. The expectation of t raised to the event count then sums the Poisson probabilities multiplied by t to the n. The resulting series is the exponential series with argument lambda times t.

Independence lets us multiply the separate expected values. Combining the exponentials adds their exponents. At s equal to one every term in the exponent cancels, so the probabilities sum to one. At zero, only the constant coefficient survives. Every clone size is positive, so the same calculation has a direct interpretation. A culture contains zero mutants exactly when every generation contains zero events. Each factor then contributes the probability exponential of minus lambda.

Differentiating once at one brings down the mutant count. Equivalently, each generation contributes the expected number of events times the size of one clone. Shift the event one generation later. There are twice as many divisions, but each clone is half as large. The two effects cancel in the mean, which is why the blue bars are all the same height. Add capital G equal contributions to get the stated mean.

Variance treats the clone multiplier differently. Multiplying a random count by a doubles its scale when a doubles, and squares that multiplier in the variance. Independent generations contribute additive variances, and a Poisson count has variance lambda. Factor out the mean contribution per generation and one power of the clone size remains. Its geometric sum gives the result. At six generations the ratio is sixty-three over six. For independent induced events with a Poisson final count the ratio would be one. With few cultures, the earliest jackpots can easily escape observation.

## 04:40 What zero cultures tell us

Here each square stands for one culture, and blue identifies cultures containing zero mutants. The occupied category includes any positive count, from a single cell to a jackpot. For capital C independent cultures of comparable size, capital C zero counts how many are empty. Its distribution is binomial. Each empty culture supplies a factor p zero, each occupied one supplies one minus p zero, and the binomial coefficient counts which cultures could have been empty.

The logarithm turns the likelihood into a sum. Differentiate it with respect to p zero. The empty count contributes a positive term and the occupied count contributes a negative one. Set their sum to zero and cross multiply. The terms containing p zero collect into capital C times p zero, giving the observed empty fraction as the maximizing probability. The second derivative is negative in the interior. Invert the exponential to express that maximum as a mutation probability per division.

In the notes' example, thirty-seven out of a hundred cultures are empty. The minus log is just under one, so the estimated mean number of events is about one per culture. Divide by the number of opportunities to obtain the per-division probability. If every culture is empty, the likelihood peaks at zero mutation probability. If none is empty, the model has no finite maximum for mu. The zero method trades information about positive counts for immunity to their enormous range. It still relies on reliable detection and a common opportunity count.

## 06:32 Shannon entropy and Hill numbers

Turn now from family histories to a community of species. Pick one individual at random. The chance of picking species i is its relative abundance, p sub i. There are more surprises when the two colors occur equally often. In the skewed community you could guess blue most of the time and do fairly well. The surprise associated with an outcome of probability p is minus the natural log of p. Average surprise gives Shannon entropy in nats. Exponentiating gives the number of equally abundant species with that entropy.

Can we vary how much importance a rare species gets? Take each abundance to the power q. For q above one, small probabilities shrink rapidly. Apply the logarithm and divide by one minus q to get Renyi entropy. Exponentiating gives the Hill number. At q equal to one the expression for entropy has zero over zero, because abundances sum to one. Differentiate numerator and denominator with respect to q. The derivative of p to the q is p to the q times log p. The limit recovers Shannon entropy.

At order zero each observed species contributes one to the sum. At order two the sum of squares is the probability that two independent draws match. Its reciprocal is the inverse Simpson effective count. At very high order, factor the largest probability out of the power sum. The remaining factor stays between one and the number of species. Its exponent tends to zero, leaving one over the largest probability. For abundances two thirds and one third, the four benchmark orders give the descending values shown.

A whole curve gives more information than a single index. For two equally abundant species the curve is flat at two. Indeed the power sum for m equally abundant species is m to the one minus q, and taking the reciprocal exponent gives m. For the uneven pair, increasing q shifts attention toward the common species. Richness can jump when sampling detects a rare species for the first time. The higher orders are generally less sensitive to such detections. Report which order you use and what your sampling can resolve.

## 09:03 What if two species are similar?

Imagine drawing an individual and trying to find others like it. With exact species matching, the fraction like species i is simply p sub i. If nearby species are partly similar, include a fraction of their abundance as well. In matrix Z, row i tells us how much each other species contributes to the resemblance of a draw of type i. The weighted sum is its ordinary, or similarity-adjusted, abundance. Two close relatives can then behave like a single common group.

In the Hill formula, write p to the q as the sampling weight p times p to the q minus one. Keep the sampling weight, and replace the second abundance by the similarity-adjusted abundance. This gives Leinster Cobbold diversity. The order-one limit follows by the same differentiation as before, now using the log of the adjusted abundance. If Z is the identity, only exact species matches contribute and we recover the original Hill spectrum.

Consider two equally abundant species whose mutual similarity is z. For either species, its own half contributes fully and the other half contributes z times one half. Both adjusted abundances are equal. Because the sampling weights sum to one, the power sum is just that common abundance to the q minus one. After taking the outer power, it becomes the reciprocal. The curve runs from two distinct species at zero similarity to one effective species at complete similarity. This equal-adjusted-abundance example gives the same result at every order.

Rao's quadratic diversity asks a different sampling question. Draw two individuals independently and average their dissimilarity. In this grid, each square is an ordered pair. Same-species pairs contribute zero. If all cross-species distances are one, the sum is exactly the probability of different species, the Gini Simpson index. Inverse Simpson instead reports an effective number. If similarity is one minus dissimilarity, mean similarity is one minus Q, and the reciprocal of that mean is the similarity-sensitive effective count at order two.

## 11:30 Reading diversity on the tree of life

On a phylogenetic tree, two leaves can be close because they share a recent ancestor. Compare two equally weighted samples with the same number of leaves highlighted. The upper pair shares a short path through a nearby ancestor. The lower pair crosses a deep split. If paths measure evolutionary distance, the lower pair is less similar and yields greater effective diversity under the displayed map. The scale ell has the same units as distance. Increasing it makes any fixed distance count as more similar. Tree inference and the conversion scale are modeling choices.

When only taxonomy is available, we can assign illustrative similarities by rank. Here distinct species in one genus get point eight, and distinct genera in one family get point five. These values encode a judgment about resemblance. The notes contrast a pond with ten green frog species and another with a frog, a fish, and a turtle. The first has higher richness. The second can have higher similarity-sensitive diversity if the frog species resemble one another strongly enough.

The canopy butterfly comparison illustrates how a ranking can reverse. For a numerical illustration, give habitat A four equally common close relatives and habitat B three equally common distinct species. Each species in A gets its own quarter plus point eight times the other three quarters, so its adjusted abundance is point eight five. The effective count is about one point one eight, below B's three. The counts and coefficients on screen are illustrative. The lecture's comparison concerns habitats whose butterflies span different numbers of genera.

The lecture also compares gut samples from a lean child and an obese mother. Adding sequence similarity can reduce the effective counts and change the ordering of the profiles, because several bacterial types may be close relatives. The comparison is between two individuals and cannot establish a causal relationship with body weight. How bacterial types are defined is itself a modeling decision. Both halves of the lecture turn on what a count represents. In the first, descendant counts amplify early events. In the second, many named types can represent fewer distinguishable groups.
