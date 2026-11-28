# New records, November 2026

Four computer-checked results (ten bounds in all) that improve published bounds in combinatorics, matrix
multiplication and quantum circuit compilation. Each folder has the certificate, a short README with the claim
and the previous best (with where I read it), and a checker that uses only the Python standard library and
exact integer arithmetic. The checkers do not depend on the code that found the certificates.

| folder | result | previous best | checker |
|---|---|---|---|
| `erdos-gyarfas-f6` | f(6) <= 8692 (cubic graph, no cycles of length 4, 8, 16, 32, 64) | 10522 (Henry, Zenodo preprint; before that 32640, Garcia, arXiv:2609.04686) | `checker_fk.py` |
| `hales-jewett` | HJ(10,2) >= 29312, HJ(6,3) >= 8012, HJ(11,2) >= 63612, HJ(12,2) >= 99992, HJ(13,2) >= 319982, HJ(14,2) >= 448170, HJ(15,2) >= 915042 | 18434, 6552, 36872, 93188, 189188, 447944, 914778 (Mouhib's repo, arXiv:2611.22205) | `check_hj.py` |
| `matmul-3x12x16` | <3,12,16> with 431 products over the integers | 432 (FastMatrixMultiplication table, integer and ternary columns) | `check_scheme.py` |
| `tcount-gf2-5` | T-count 47 for the GF(2^5) multiplier, Vandaele branch | 49 (arXiv:2603.29894, Table I) | `check_tcount.py` |

Previous bests were read from the live sources on 28 Nov 2026.

## Verifying

    sh verify_all.sh

runs everything (about half a minute, mostly the Hales–Jewett check) and ends with `ALL PASS`. Each folder also has
its own `verify.sh`. Every `verify.sh` also runs a damaged or invalid input that has to be rejected, so a
checker that accepts everything would be noticed. Needs python3 (3.8 or newer); gcc is optional and only used
for one extra cross-check of the graph.

## What these are and are not

These are bounds for single table entries, not breakthroughs. Some gaps are small (HJ(14,2) and HJ(15,2) improve by
well under 0.1%; the matrix multiplication scheme saves one product, and only in the integer column, since 428
is already known over the rationals). The Erdős–Gyárfás result is a bound on f(6); it says nothing about the
conjecture. For the Hales–Jewett cells the checker tests the criterion from Mouhib's paper (Proposition 3); it
does not rebuild the colouring or re-prove the proposition. The README of each folder lists what was and was not
checked. Better values may exist that I have not seen.

## Credits

Search and verification were done with help from AI tools (Claude, DeepSeek and others). The constructions
build on Garcia's vertex-replacement construction and Royle's cage tables (f(6)), Mouhib's power-residue
colourings (Hales–Jewett), the FastMatrixMultiplication catalogue (matrix multiplication), and the VarTODD
paper and code by Fisher et al. (T-count).
