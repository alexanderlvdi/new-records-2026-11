# New records, November 2026

These are results from an AI research system I built that runs around the clock, looks for open problems with
exactly checkable answers, and keeps a result only after independent checks pass. This page is kept up to date
as new results are verified.

## All results

| result | previous best | proof |
|---|---|---|
| Cap set capacity > 2.2296 | 2.2292 (Lu, 2026); before that 2.2202 (DeepMind FunSearch) | listed in [Terence Tao's table of optimization constants, row 4a](https://teorth.github.io/optimizationproblems/constants/4a.html) |
| 19 improved covering arrays (strength 2, 3 and 4) | the public covering array tables | [merged into ca-tools, PR #87](https://github.com/chrispbsmolen/ca-tools/pull/87) |
| Hales-Jewett: 12 new lower bounds, up to HJ(19,2) >= 23951378 and HJ(17,3) >= 39999914 | e.g. HJ(19,2) >= 23699972 (earlier entry, Mouhib repo); HJ(17,3) >= 11766218 (the HJ(17,2) entry) | `hales-jewett/` in this repo |
| Schur number S(8) >= 5382 | 5372 | `schur-s8/` in this repo |
| Erdős-Gyárfás f(6) <= 8692 | 10522 | `erdos-gyarfas-f6/` in this repo |
| <3,12,16> matrix multiplication with 431 products over the integers | 432 | `matmul-3x12x16/` in this repo |
| T-count 47 for the GF(2^5) multiplier | 49 | `tcount-gf2-5/` in this repo |
| Hypergraph partitions on titan23 circuits: LU230 k=4 eps 1 cut 5304, LU230 k=3 cut 4616, SLAM_spheric k=3 cut 2634, sparcT1_core k=4 cut 2168 (eps 2) | 5405, 4648, 2677, 2174 (UCSD/ABKGroup partitioning leaderboard) | `hgp-titan23/` in this repo |
| Reducible progression-free set of size 40 in F_11^2 (rate 6.3246) | 36, the product {0..5} x {0..5} (rate 6, arXiv:2211.02588 digit set) | `f11-reducible-d2/` in this repo |

The folders in this repo hold the certificate for each result, a short README with the claim and the previous
best (with where I read it), and a checker that uses only the Python standard library and exact integer
arithmetic. The checkers do not depend on the code that found the certificates.

| folder | result | previous best | checker |
|---|---|---|---|
| `erdos-gyarfas-f6` | f(6) <= 8692 (cubic graph, no cycles of length 4, 8, 16, 32, 64) | 10522 (Henry, Zenodo preprint; before that 32640, Garcia, arXiv:2609.04686) | `checker_fk.py` |
| `hales-jewett` | HJ(t,2) for t = 10..19, HJ(6,3) and HJ(17,3) | Mouhib's repo, arXiv:2611.22205 | `check_hj.py` |
| `schur-s8` | S(8) >= 5382 | 5372 (arXiv:2610.31362) | `check_schur.py` |
| `matmul-3x12x16` | <3,12,16> with 431 products over the integers | 432 (FastMatrixMultiplication table, integer and ternary columns) | `check_scheme.py` |
| `tcount-gf2-5` | T-count 47 for the GF(2^5) multiplier, Vandaele branch | 49 (arXiv:2603.29894, Table I) | `check_tcount.py` |
| `hgp-titan23` | balanced partitions with 5304 (LU230, k=4, eps 1), 4616 (LU230, k=3), 2634 (SLAM_spheric, k=3) and 2168 (sparcT1_core, k=4) cut nets at eps 2 | 5405, 4648, 2677, 2174 (leaderboard at vlsicad.ucsd.edu/partitioning) | `check_hgp.py` |
| `f11-reducible-d2` | reducible set with 40 points in F_11^2 | 36 (product of {0..5}, arXiv:2211.02588 digit set; no larger value seen in arXiv:2401.12802 or 2611.40206) | `check_reducible.py` |

Previous bests were read from the live sources on 28-29 Nov 2026.

## Verifying

    sh verify_all.sh

runs everything (about a minute, mostly the Hales–Jewett check) and ends with `ALL PASS`. Each folder also has
its own `verify.sh`. Every `verify.sh` also runs a damaged or invalid input that has to be rejected, so a
checker that accepts everything would be noticed. Needs python3 (3.8 or newer); gcc is optional and only used
for one extra cross-check of the graph.

## Scope

These are bounds for single table entries, not breakthroughs. Some gaps are small (HJ(14,2) improves by
well under 0.1%; the matrix multiplication scheme saves one product, and only in the integer column, since 428
is already known over the rationals). The Erdős–Gyárfás result is a bound on f(6); it says nothing about the
conjecture. For the Hales–Jewett cells the checker tests the criterion from Mouhib's paper (Proposition 3); it
does not rebuild the colouring or re-prove the proposition. The README of each folder lists what was and was not
checked. Better values may exist that I have not seen.

## Credits

Search and verification were done with help from AI tools (Claude, DeepSeek and others). The constructions
build on Garcia's vertex-replacement construction and Royle's cage tables (f(6)), Mouhib's power-residue
colourings (Hales–Jewett), the width-10 template of arXiv:2607.15034 and McKenna's S(6) colouring (Schur), the FastMatrixMultiplication catalogue (matrix multiplication), and the VarTODD
paper and code by Fisher et al. (T-count).
