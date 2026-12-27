# Critical collapse in D dimensions: graphs of the solutions

Tap a graph to enlarge it.

## Solution 1 over the whole range

The echo period and the critical exponent of Choptuik's solution at every D solved, from 3.0000056 to 100,000. The outlined ranges were published by others. Below them are the error of each period, the range that each solver, formula and proof covers, and how both quantities approach their limits.

![Solution 1 at every D: echo period, critical exponent, error, ranges covered, and the approach to the limits](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solution-1-whole-range-10.svg)

## The solutions at infinite dimension

Dots are solved: 1 to 50, then every fifth to 100. The line is a forecast from solutions 15 to 50, fixed before 51 was solved. At 100 it gave a period of 0.4075, and the solve gives 0.4076. The formula behind it is still only an estimate: it misses the frequency and amplitude marks we set for it. Below it: the scalar field at the center for solutions 1, 4 and 16.

![Echo period of solutions 1 to 100 at infinite D, with a forecast, and the field at the center](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solutions-at-infinite-D-6.svg)

## The solutions by dimension

Each curve is one solution. A mark with a hole is not final. Solution 3 reaches D 3.0017. Its period is highest near D 3.07, at 14.98, and falls below that, as the first two do. New: solution 4 reaches D 5.18, solution 5 D 7, solution 6 D 8.25, solution 7 D 12.2, solution 8 D 17.6, solution 9 D 19, solution 10 D 21 and solution 11 D 25. A curve stops where solving stopped, not where the solution ends.

![Echo period of every solution found, against the dimension D](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solutions-by-dimension-14.svg)

## Every point, by the method that solved it

All 4,357 points of the 11 solutions, including the newest ones. The color is the method. A ring is a point that is not final, and gray points are fitted between solves. The bottom panel gives each solution its own lane, so points of two methods at the same dimension don't hide each other. Near D = 3 almost everything comes from Reiterer and Trubowitz's equations, for solutions 4 and up most points come from the power series, and a grid in the logarithm of the radius gives the lowest points of solutions 4 to 10.

![Echo period of every solution against the dimension D, colored by method, and one lane per solution](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solutions-by-method-3.svg)

## Solution 1 at every dimension, and toward 3

The critical solution itself. Top: all dimensions solved, 3.0000056 to 100,000. Middle and bottom: the same curve enlarged twice toward D = 3. The period rises to 3.4668 near D 3.76, falls to 1.917 near D 3.0011, and rises again to 2.966 at the last point. Whether it settles at D = 3 is open.

![Echo period of solution 1 at every D, then from D 3 to 4, then from D 3 to 3.1](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solution-1-toward-3-dimensions-1.svg)

## Solutions 1 to 4 at the Cauchy horizon

Each solution shrinks to a singular point. The light that leaves that point forms the Cauchy horizon: past it, the equations no longer say what happens. We followed four solutions there: solution 1 from D = 3.11 to 100, solution 2 from 7 to 80, solution 3 at 47 and 54, and solution 4 from 30 to 37. More are running.

- Top: the field's slope across the horizon goes like (distance to the horizon) to the power ε. For every solution ε lies almost exactly on the line (D − 4)/2. Below D = 4 it is negative, so the slope and the curvature grow without bound. From D = 4 up they stay finite.
- Bottom: the size of the wave that runs along the horizon. It is small for every solution, and nearly level for solutions 1 and 2 at high D. Filled dots were solved on two grids that agree, hollow ones on one grid so far.

At D = 4 solution 1 repeats [Martín-García and Gundlach (2003)](https://arxiv.org/abs/gr-qc/0304070), who found the same ε. [Ecker, Ecker, Grumiller and Jechtl (2026)](https://arxiv.org/abs/2602.10185) asked for the other dimensions. Those values come from one program so far.

![The exponent at the Cauchy horizon against the dimension D, on the line (D - 4)/2, and the size of the wave along the horizon for solutions 1 to 4](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/cauchy-horizon-2.svg)

## The echo-free solutions

A second kind of solution. The field repeats nothing: it drifts at a steady rate r, so there is no echo period to plot. The solutions are counted from the slowest drift: 1, 2, 3 and so on.

One formula covers them all, within 1% of every solved value. For solution j at dimension D:

1/r² = 1/(D − 2) + 1/s, with s = 2j − 5/2 + 1.82 (1 − r²/(2(D − 2)))/r

Solution 1 is exact, with s = 1. For large r and large D, the formula without its 1.82 term is proved. That term is fitted to the solved values.

Top: the first 100 at infinite dimension. Middle: solutions 1 to 8 from D 3.1 to 502. Bottom: the field at the center for solutions 1, 2 and 3, beside echoing solution 1.

![Drift rate of the first 100 echo-free solutions at infinite D, of the first eight by dimension, and the field at the center beside an echoing one](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/echo-free-solutions-4.svg)

### A more accurate formula at infinite D

With t = (√(r² + 8) − r)/2, that is r = 2/t − t:

4/t² + t²/2 − 3/2 = 2j + 0.9102721693 t + 0.1013234477 t³ − 0.0113637369 t⁵ + 0.0001833520 t⁷ + …

The left side, and that only odd powers of t follow it, have a proof by hand. An independent reader found no wrong step in it; one estimate was written out after that and has not been read again. The decimals are fitted. The terms shrink at first and grow later, so this is a very good approximation and not an exact equation. Every solution from number 40 to 100,000 is solved. With the four numbers above r is off by at most 3 parts in 10¹², and with seven numbers by at most 1 part in 10¹⁸, both at number 40. Solution 100,000 has r = 447.2108049688.

![Correct digits of the drift rate by solution number, for four versions of the formula](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/echo-free-formula-accuracy-1.svg)

### The same formula in every dimension

With 1/R² = 1/r² − 1/(D − 2), t = (√(R² + 8) − R)/2 and q = 1 − r²/(D − 2):

4/t² + t²/2 − 3/2 = 2j + g₁(q)/r + g₃(q)/r³ + g₅(q)/r⁵ + g₇(q)/r⁷

g₁ = 0.9102721693 (1 + q), and g₃ to g₇ are polynomials in q. That makes 20 fitted numbers for every solution and every dimension. r is off by at most 1.3% at solution 3, 0.02% at solution 6 and 0.006% at solution 8, from D 3.1 to 502. The left side and the odd powers have a proof by hand for large r, which nobody else has read yet. At one fixed D it is only tested. Solution 2 is too low for the formula.

![Drift rate of solutions 1 to 8 by dimension: solved points on the lines of the formula](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/echo-free-formula-every-dimension-1.svg)

Numbers and code: [github.com/nmoinvaz/choptuik-large-d](https://github.com/nmoinvaz/choptuik-large-d). The code, the computations and this note were produced by Claude (Anthropic) under my direction.
