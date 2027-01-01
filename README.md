# Graphs of choptuik-large-d

Every graph of the project on scalar fields that collapse at the edge of a black hole, in any number of dimensions D.
[INDEX.md](INDEX.md) lists all of them with what each one says; every topic folder shows its graphs with pictures.
Graphs show computed results. What is proved says so on the graph.

## Names

A graph is called by its ID, for example [F007](flips/F007-one-flip-is-a-magnet.svg).

| part | example | rule |
|---|---|---|
| folder | `flips/` | the topic |
| ID | `F007` | the topic's letter and three digits, given once, never reused |
| name | `one-flip-is-a-magnet` | what it shows, in two to six plain words |

An improved picture keeps its ID and file name; the older ones are in the file's history on GitHub.
A new statement or new axes get a new ID.
A graph that turned out wrong stays and is marked `withdrawn` or `replaced by` another one.

| letter | folder | what it holds |
|---|---|---|
| P | [periods](periods/README.md) | the echo period |
| S | [solutions](solutions/README.md) | where the solutions exist, their shapes |
| F | [flips](flips/README.md) | the field on the light cone |
| C | [center](center/README.md) | the center and the core |
| G | [growth](growth/README.md) | growing round disturbances |
| N | [nonround](nonround/README.md) | disturbances that are not round |
| L | [light](light/README.md) | light rays and light rings |
| W | [waves](waves/README.md) | waves on the solutions |
| K | [collapse](collapse/README.md) | tuned collapses, the critical exponent |
| E | [echofree](echofree/README.md) | solutions without an echo |
| H | [horizon](horizon/README.md) | the Cauchy horizon |
| M | [maps](maps/README.md) | how things hang together |

## Twelve to start with

<!-- graphs: S002 P002 P013 F001 F007 L019 L022 W011 N002 G012 E001 M006 -->

### S002 Choptuik's solution, solved from D = 3.0000056 to 100,000

The echo period and the critical exponent of Choptuik's solution are known from D 3.0000056 to 100,000, and both approach their limits like 1/(D - 2).

![S002: Choptuik's solution, solved from D = 3.0000056 to 100,000](solutions/S002-choptuik-solution-whole-range.svg)

### P002 The echoing solutions 1 to 11 across the dimensions

At low D a higher solution has a longer echo, and between about D 44 and 93 the order turns over.

![P002: The echoing solutions 1 to 11 across the dimensions](periods/P002-echo-period-of-every-solution.svg)

### P013 Echo length by dimension: derived from the equations, checked against solved points

The echo periods of solutions 1 to 7 follow from the equations at infinite D alone, within 1 % wherever the lines are drawn and far better above D 10.

![P013: Echo length by dimension: derived from the equations, checked against solved points](periods/P013-period-derived-from-infinite-d.svg)

### F001 On the light cone, solutions 2, 3 and 4 make the same flip. They differ only in how long they wait for the next one

At D 4 solutions 2, 3 and 4 share one flip of the field on the light cone and differ only in how long the field keeps its steady rate between two flips.

![F001: On the light cone, solutions 2, 3 and 4 make the same flip. They differ only in how long they wait for the next one](flips/F001-same-flip-longer-wait.svg)

### F007 One flip of an echoing solution is the flip of a small magnet

The flip of an echoing solution obeys the law of a small magnet switched by a field sqrt(D - 1) times its holding field; the match holds for one flip, not for what triggers the next.

![F007: One flip of an echoing solution is the flip of a small magnet](flips/F007-one-flip-is-a-magnet.svg)

### L019 Choptuik's solution: its two light rings, and where they merge

The two light rings of Choptuik's solution close in on each other and vanish together at D 3.463.

![L019: Choptuik's solution: its two light rings, and where they merge](light/L019-choptuik-two-rings-merge.svg)

### L022 Every pair of light rings found ends where light swings a whole number of times in half an echo

Every pair of light rings found for solutions 1 to 4 ends at the D where light swings a whole number of times around its ring in half an echo.

![L022: Every pair of light rings found ends where light swings a whole number of times in half an echo](light/L022-ring-pairs-end-at-whole-swings.svg)

### W011 Light rings hold a wave, and the held wave grows

A light ring holds a wave that grows there; above the end of the rings the wave leaks out through the light cone and grows less, 1.08 times per half echo at D 3.5.

![W011: Light rings hold a wave, and the held wave grows](waves/W011-light-rings-hold-a-wave.svg)

### N002 Just below 4 dimensions, solution 1 stops being stable against going out of round

Choptuik's solution goes out of round with two lobes below D 3.97, and shapes with more lobes start to grow at lower D.

![N002: Just below 4 dimensions, solution 1 stops being stable against going out of round](nonround/N002-two-lobes-grow-below-four.svg)

### G012 Solutions 2 to 10 on one scale: k / (D - 2), k the number of the solution

On the scale solution number over D - 2 the two lowest growth dots of solutions 2 to 7, 9 and 10 meet at nearly the same place, 0.116 to 0.138.

![G012: Solutions 2 to 10 on one scale: k / (D - 2), k the number of the solution](growth/G012-lowest-dots-meet-on-one-scale.svg)

### E001 The echo-free solutions at infinite dimension

There is a second kind of solution whose field drifts at a steady rate and never repeats, and one formula gives its rate within 1 %.

![E001: The echo-free solutions at infinite dimension](echofree/E001-echo-free-solutions-drift.svg)

### M006 How the results on the self-similar solutions of a collapsing scalar field hang together

A map of which results explain each other and which eight links were missing on 31 December 2026; gaps 1 and 3 have been worked on since (F1361, F1367). **Status: replaced by M008.**

![M006: How the results on the self-similar solutions of a collapsing scalar field hang together](maps/M006-how-it-hangs-together.svg)

<!-- /graphs -->

## Tools

`graphs.csv` is the source: one row per graph with what one sees in it, what it says, for which solutions and D, whether it
still holds, and the names it had before. The descriptions follow the dark mode; lines called white there are black in light mode.

| command | what it does |
|---|---|
| `python3 tools/graphs.py find light ring` | lists the graphs whose texts hold all the words |
| `python3 tools/graphs.py new F` | prints the next free ID of a topic |
| `python3 tools/graphs.py index` | writes INDEX.md, the folder pages and the twelve above from graphs.csv |
| `python3 tools/graphs.py check` | fails unless files, names, rows and pages agree |

To add a graph: take an ID with `new`, save the SVG under its name, add its row to `graphs.csv`, run `index`, then `check`.
