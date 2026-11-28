# Hales–Jewett lower bounds, two colours (and one three-colour cell)

**Statement.** HJ(t, r) is the least n such that every r-colouring of {1..t}^n has a monochromatic
combinatorial line. Each certificate here gives HJ(t, r) >= p + 1 for a prime p.

**Method.** This is the power-residue construction of Mouhib, "More lower bounds for Hales–Jewett and van der
Waerden numbers", arXiv:2611.22205 (Proposition 3, which extends Rabung's colouring). A certificate is a prime p
with r | p-1, a primitive root g, and a set S of t residues whose weights have both parities. If every shift of
S in F_p meets at least two classes of x -> ind_g(x) mod r (condition R), the paper gives a colouring of [t]^p
with no monochromatic line, so HJ(t, r) >= p + 1. The checker tests those conditions exactly. It does not
write out the colouring of [t]^p (too large) and it does not re-prove the proposition.

| cell (t, r) | new bound | p | previous best | source of previous best |
|---|---|---|---|---|
| (10, 2) | 29312 | 29311 | 18434 | Mouhib's certificate repo |
| (6, 3) | 8012 | 8011 | 6552 | Mouhib's certificate repo |
| (11, 2) | 63612 | 63611 | 36872 | Mouhib's certificate repo |
| (12, 2) | 99992 | 99991 | 93188 | Mouhib's certificate repo |
| (13, 2) | 319982 | 319981 | 189188 | Mouhib's certificate repo |
| (14, 2) | 448170 | 448169 | 447944 | Mouhib's certificate repo |
| (15, 2) | 915042 | 915041 | 914778 | Mouhib's certificate repo |

"Mouhib's certificate repo" is github.com/ysmouhib/hj-vdw-reproducibility (`certificates/algebraic.json` and the
README's blow-up table), read on 28 Nov 2026 with no open pull requests. In that repo the best value for (6, 3) is 6552, from a
blow-up of a two-colour cell; the paper's own table has 6200 for (6, 3), 15662 for (10, 2) and 32174 for (11, 2).
Cells with t >= 12 are only in the repo (it says they are new in a forthcoming preprint), not in the arXiv v1
table. The (14, 2) and (15, 2) improvements are small (0.05% and 0.03%); the others are larger.

**Files.** `certificates.json` (the seven certificates), `check_hj.py`, `verify.sh`.

**Verify.** `python3 check_hj.py certificates.json` (about 20 seconds). It first runs four controls (a bad set, a
non-primitive g, a composite p, which must fail, and a row from the paper's Table 1, which must pass), then checks
all seven certificates and prints `VERDICT: PASS`.

**Limits.** These are lower bounds for single cells only. Larger values may exist for the same cells; we did not
search above these primes exhaustively.
