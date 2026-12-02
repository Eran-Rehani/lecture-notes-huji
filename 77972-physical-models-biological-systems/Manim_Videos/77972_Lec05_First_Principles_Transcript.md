# 77972 Lecture 05 from first principles

English narration for the revised Manim video. Times mark the start of each scene.

## 00:00 What a detector measures

A machine shines a laser on one cell. A detector gives you a number. Is that number a property of the cell, or does it also depend on how the machine measures it? The dot shows one reading. Measure a few hundred cells and you can see how much that reading varies.

Physical Models of Biological Systems. Lecture five covers continuous distributions, fluorescence compensation, and principal components. In each case we will start with the measurements and work out what we can learn from them.

To compare two organisms, you need a number for how far apart they are. To compare cells, you can give each cell one coordinate per measurement. A group of cells makes a cloud of points. The shape of that cloud can reflect what the cells do and how you measured them.

## 00:51 Genome similarity and community distance

Put two pieces of DNA side by side so you can compare letters from corresponding positions. The box marks one mismatch. Across the stretches you can line up, work out what fraction of the letters match. That gives you average nucleotide identity, or A N I. Record the fraction of the genome you could align as well. A high match in a small portion gives you less evidence about the rest.

Each bar counts pairs of organisms with a particular range of A N I values. In many bacterial databases, people use a value near ninety five to ninety six percent as a guide for grouping species. The gap you see can change with the organisms in the database. A pair with ninety nine percent identity across a small aligned part still leaves most of the genome untested.

For more distant organisms, look for genes they share. You might use a set of about a hundred and twenty single copy core genes, or compare the sixteen S ribosomal RNA gene. Use the differences among these sequences to estimate a tree. Each tip is an organism. The branches tell you which organisms share more recent ancestors.

Follow the branches from one tip to the other and add their lengths. Each length estimates the number of substitutions per site along that branch. To turn distance into similarity, divide it by a distance scale and take the exponential of the negative result. At zero distance the similarity is one. As the distance grows, the similarity falls toward zero.

Now compare two communities. For each branch, look down the tree toward its tips. Does community A have any organisms there? Does B? The green and blue twigs belong to just one community. Both communities have a descendant below the gray branches, so both represent that part of the tree.

UniFrac divides the length found in one community alone by the length found in either community. Each branch counts once in the denominator, even if both communities have descendants there. Replacing an organism with a close relative can change only a short twig. Replacing it with a distant relative can change a longer branch.

In this tree, A alone has a branch of length zero point three. B alone has zero point two. Add them and you get zero point five. The total is one once you include the shared half. Divide and you get one half. To include abundance, assign each branch the fraction of each community below it, then compare those fractions.

## 03:38 Probability density and cumulative probability

Give every cell one number for its brightness. Put each number on the horizontal axis. Many cells land in nearly the same spot, so the strip gets hard to read. Count how many dots fall between two marks on the axis. Dividing that count by the total gives the observed fraction in that interval.

A histogram divides the axis into bins. Draw each bar so its area is the fraction of all the cells in that bin. Area is height times width, so a fraction of zero point one over a width of zero point one needs a height of one. If the same probability fits in a narrower interval, the height rises above one. The area still gives the probability.

Start with a thousand cells. One bin holds a hundred of them. It is one unit wide, so its height is a hundred divided by a thousand, divided by one. That gives zero point one per unit. The other bin also holds a hundred cells, but it is two units wide. Its height is half as big, zero point zero five per unit. Multiply each height by its width. Both bars have area zero point one.

You can keep all the same readings and change the look of the histogram just by changing the bin edges. Try another display. For any mark on the axis, count the readings at or below it and divide by the total. The graph steps up as you pass each reading and reaches one after the last. This is the empirical cumulative distribution.

Two nearby points on that cumulative curve count many of the same cells, so their errors are related. To fit a probability model, work with the individual readings. For each candidate model, evaluate its density at each reading. Under independent sampling, multiply those values, or add their logarithms. Pick the parameters that make the result largest. That is maximum likelihood.

## 05:38 Differential entropy and mutual information

For a set of outcomes, take the negative log of each probability and average those numbers using the probabilities as weights. For a continuous reading, divide the axis into thin bins. A bin's probability is about its density times its width. The negative log splits into a density term and a width term. The width term is the same for every bin if they all have the same width. Differential entropy keeps the density term and averages it over the distribution.

Start with a flat density between zero and one. It has height one, so the logarithm of the height is zero. Now divide each reading by two. The supported interval shrinks to half its width. The height doubles so the area stays one. The log of the height is now log two everywhere inside the box. Average it with a minus sign and you get minus log two, about minus zero point six nine nats.

Measure the same length with marks spaced half as far apart. The numerical coordinate doubles. An interval that measured one unit now measures two. The density per unit drops by half, so the probability stays the same. Taking the negative log of the new density adds log two to the entropy. The formula gives the same rule for any nonzero scale factor.

To measure dependence between two readings, compare the joint density with the product of their separate densities. Independence means those two quantities agree. The log of their ratio is then zero. Now change the scale of each reading on its own. Each rate of stretching appears once in the joint density and once in the product underneath. They cancel. The probability weight used for the average stays the same too.

You can change each sensor's scale using a curved calibration, as long as you can undo it. The derivative tells you how much the scale stretches near a given point. The same cancellation works point by point. Once you average the log ratio, you get the same mutual information.

Take two independent Gaussian readings, X and Y, with the same variance. Keep X and replace the other reading with X plus Y. A large X now tends to make the second coordinate large, because X appears in both. For this pair, the mutual information goes from zero to about zero point three five nats. The invariance rule was about changing each axis on its own.

## 08:10 Gaussian widths and angles

A Gaussian is a bell shaped density. Mu sets its center. Sigma sets its width. The negative log of its density has a constant part and a part that grows with squared distance from the center. Divide that squared distance by twice the variance. Its average is one half, since the mean squared distance is the variance. Add the constant and you get the entropy on screen. A flat density with the same entropy has width about four point one three times sigma.

Slide the bell sideways. Every density value still covers the same amount of horizontal space, so the entropy stays put. Now double sigma. You stretch the coordinate by two, so the entropy goes up by log two. Among densities with a fixed variance, a Gaussian has the greatest differential entropy.

Think about time of day. A reading just before midnight and one just after midnight are close, even though the numbers near twenty four and zero look far apart. Draw time on a circle and the two readings become neighbors. On the circle, the density has to join smoothly at the place where you cut it open to label the angle.

The von Mises density uses the cosine of the angle from the center. Cosine repeats every full turn, so the density joins at the seam. When kappa is zero, the exponential is constant and all angles are equally likely. Raise kappa and the density concentrates near the preferred angle.

Draw the two angles as arrows. One sits on each side of zero. Average their horizontal and vertical components, then read the direction of the resulting arrow. It points near zero. The ordinary average of the angle numbers would land halfway around the circle. In a tight cluster, you can approximate the top of the von Mises curve with a Gaussian whose variance is about one over kappa.

## 10:07 Fluorescence spillover and compensation

Cells pass the laser one at a time. The instrument records scattered light and light emitted by fluorescent labels. Forward and side scatter give clues about properties such as size and internal structure. Each fluorescence detector adds a number. Put two readings on the axes and each cell contributes one point. A gate draws a boundary around a portion of that cloud.

A dye emits light across a range of wavelengths. Each colored curve shows one dye. Each shaded band shows which wavelengths a detector accepts. The green curve extends into the second detector's band. Some light from the green dye therefore shows up in the second channel. That is spillover. You can measure it with cells carrying one dye at a time.

Use a simple model. Each detector gets ninety percent of the signal meant for it and ten percent of the other signal. If the first dye gives a hundred units and the second gives zero, the instrument records ninety and ten. The matrix writes those two sums for any cell. Alpha is the fraction that crosses over. Here alpha is zero point one.

Picture a collection of cells with two independent signals. The original cloud has no preferred diagonal. If one cell has a large first signal, some of it lifts the second reading too. The same thing happens in the other direction. The recorded cloud tilts up. To calculate the covariance, multiply the parts with a common source. Each source contributes ninety percent times ten percent, multiplied by its own variance.

Set each original variance to one. To get the variance of one detector reading, square its weights and add. Zero point nine squared plus zero point one squared gives zero point eight two. For the covariance, both sources contribute zero point zero nine, so the sum is zero point one eight. Divide zero point one eight by zero point eight two to get a correlation near zero point two two. We started with independent signals.

Compensation undoes the mixing using coefficients measured with single dye controls. Add the two recorded numbers and you recover the original sum. Subtract them and you get zero point eight times the original difference. Divide by zero point eight, then use the sum and difference to recover the separate readings. That division also enlarges noise in the difference. As alpha approaches one half, the detectors give almost the same reading and the division becomes unstable.

A cell with no second dye has a true second signal near zero. Detector noise and uncertainty in the correction can put the estimate above or below zero. The red points show negative estimates. They tell you about the spread of the corrected readings near the noise floor. A logarithm has no value for those negative readings.

Arcsinh gives you a way to display both signs. Near zero, its graph follows the straight line, so small positive and negative differences stay visible. Far from zero, it compresses the magnitude much like a logarithm. It keeps the sign on both sides. The formula shows how you can take the transform for any real reading.

## 13:30 Covariance, PCA, and whitening

With ten markers, you need ten coordinates for each cell. Subtract the average reading in each channel. On the diagonal of the matrix, average the square of each centered reading. That gives its variance. Off the diagonal, average the product of two centered readings. That gives their covariance. Switching the order of the two readings gives the same product.

Imagine slicing the Gaussian density at a fixed height. Seen from above, the boundary is an ellipse. You can travel farther along the long direction and stay inside that contour. The inverse covariance in the formula discounts displacements along wide directions and counts displacements along narrow directions more. The determinant controls the volume scale.

For a Gaussian with two coordinates, the mutual information depends on the correlation. At zero correlation the two coordinates are independent and the graph starts at zero. At the zero point two two we got from spillover, the formula gives about zero point zero two five nats. The instrument can create that much apparent dependence in this example.

Hold a straight line through the center of the cloud and project the points onto it. Turn the line. Along the long direction, the projected points have the greatest spread. That is the first principal axis. The perpendicular direction gives the second. In these coordinates the covariance between axes is zero. The variances along them are the eigenvalues.

In this matrix both diagonal entries are four, and both off diagonal entries are three. Multiply it by the direction one, one. Each row gives four plus three, or seven. Now try one, minus one. The result points the same way again, with scale factor one. Use unit vectors along those directions. The spread along them has variances seven and one. Of the total eight, the first axis keeps seven, or eighty seven and a half percent.

Keep one coordinate by dropping each point straight onto the long axis. To reconstruct a point, put it back on that line. The missed distance is along the perpendicular axis. Its average squared value equals the discarded variance, one here. Choosing the line with the most variance leaves the least variance behind, which is why this projection gives the smallest average squared error.

After you rotate onto the principal axes, divide each coordinate by its standard deviation. On the first axis that means dividing by the square root of seven. On the second it means dividing by one. The variances both become one and the covariance stays zero. That is whitening. It puts the axes on a common scale.

Choose values of X symmetrically around zero and square each one to get Y. Each positive X and its negative partner have the same Y. Their contributions to the covariance cancel in pairs. The covariance is zero, but knowing X gives you Y exactly. The points still trace a parabola.

Sometimes you have only the distances between pairs of samples. Principal coordinates analysis starts by squaring the distances and double centering the resulting table. This recovers a table of dot products if the distances come from points in Euclidean space. Positive eigenvalues give coordinate axes. Negative eigenvalues show that you cannot reproduce all those distances exactly with ordinary Euclidean coordinates.

## 17:10 Reading the measurements in order

If you start with organisms, decide which distance you want to compare. If you start with measurements, look at how much probability lies in an interval. When you compute differential entropy, keep track of the units because a new scale changes the density.

Suppose the two detector readings rise together. Check how much signal crosses from each dye to the other and correct for that mixing before you interpret the covariance. If you want fewer coordinates, use P C A to find the direction that keeps the most spread.

Start with the numbers the instrument recorded. Use the calibration to estimate the original signals. Then choose axes for the question you want to answer. A rotation for P C A describes the corrected points in another coordinate system, while the optical calibration estimates how much light came from each dye.
