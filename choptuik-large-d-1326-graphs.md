# Critical collapse in D dimensions: graphs of the solutions

Tap a graph to enlarge it.

## The solutions at infinite dimension

Dots are solved: 1 to 50, then every fifth to 100. The line is a forecast from solutions 15 to 50, fixed before 51 was solved. At 100 it gave a period of 0.4075, and the solve gives 0.4076. The formula behind it is still only an estimate: it misses the frequency and amplitude marks we set for it. Below it: the scalar field at the center for solutions 1, 4 and 16.

![Echo period of solutions 1 to 100 at infinite D, with a forecast, and the field at the center](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solutions-at-infinite-D-6.svg)

## The solutions by dimension

Each curve is one solution. A mark with a hole is not final. New: solution 3 reaches D 3.005. Its period is highest near D 3.07, at 14.98, and falls below that, as the first two do. Solution 4 reaches D 8.5 (its mark at D 8 is not final), solution 5 D 10.5, solution 6 D 12, solution 7 D 17, and solutions 8 and 9 D 22. Solutions 10 and 11 are solved down to D 56. A curve stops where solving stopped, not where the solution ends.

![Echo period of every solution found, against the dimension D](https://gist.githubusercontent.com/nmoinvaz/87ac1ec895a65c1e85120686a4e2af80/raw/solutions-by-dimension-11.svg)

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

Numbers and code: [github.com/nmoinvaz/choptuik-large-d](https://github.com/nmoinvaz/choptuik-large-d). The code, the computations and this note were produced by Claude (Anthropic) under my direction.
