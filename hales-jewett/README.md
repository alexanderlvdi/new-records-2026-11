# Hales–Jewett lower bounds, two colours (and two three-colour cells)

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
| (13, 2) | 340688 | 340687 | 189188 | Mouhib's certificate repo |
| (14, 2) | 448170 | 448169 | 447944 | Mouhib's certificate repo |
| (15, 2) | 1560540 | 1560539 | 914778 | Mouhib's certificate repo |
| (16, 2) | 5652650 | 5652649 | 2079072 | Mouhib's certificate repo |
| (17, 2) | 11766218 | 11766217 | 4363244 | Mouhib's certificate repo |
| (18, 2) | 23646674 | 23646673 | 8525262 | Mouhib's certificate repo |
| (19, 2) | 23951378 | 23951377 | 23699972 | Mouhib's repo README (lists the earlier entry of this folder), read 3 Dec 2026 |
| (17, 3) | 39999914 | 39999913 | no three-colour entry for t >= 11; 11766218 from (17, 2) | Mouhib's certificate repo |

Added 3 Dec 2026: (19, 2) improved to p = 23951377 with g = 5 and 19 residues. The 30 Nov value 23699972 was the best known entry; Mouhib's repo README lists it, and no larger (19, 2) value was found there on 3 Dec 2026. The new bound is about 1.1% above it.
Added 3 Dec 2026: (17, 3), with p = 39999913, g = 5 and 17 residues. The repo has no three-colour record for t >= 11 (its
largest is (10, 3) = 592598, re-read on 3 Dec 2026, no open pull requests). HJ(t, r) does not decrease as r grows, so the
comparison value is the (17, 2) entry, 11766218 (the bound of this folder, now also in the repo). The new bound is about 3.4 times that.
Added 30 Nov 2026: (19, 2). The repo has no row for t = 19, so the comparison value is its (18, 2) entry, since HJ(t, r)
does not decrease as t grows. The new bound is 23699972, about 0.2% above the (18, 2) bound of this folder.
Added 29 Nov 2026: (16, 2), (17, 2) and (18, 2), and better certificates for (13, 2) and (15, 2) (they were 319982 and
915042 in the first version of this folder). These came from a wider search over primes and primitive roots with a
difference-set rule for choosing S.

"Mouhib's certificate repo" is github.com/ysmouhib/hj-vdw-reproducibility (`certificates/algebraic.json` and the
README's blow-up table), read on 28 Nov 2026 with no open pull requests. In that repo the best value for (6, 3) is 6552, from a
blow-up of a two-colour cell; the paper's own table has 6200 for (6, 3), 15662 for (10, 2) and 32174 for (11, 2).
Cells with t >= 12 are only in the repo (it says they are new in a forthcoming preprint), not in the arXiv v1
table. The (14, 2) improvement is small (0.05%); the others are larger, and (16, 2) to (18, 2) are more than 2.5 times the previous values.

**Files.** `certificates.json` (the twelve certificates), `check_hj.py`, `verify.sh`.

**Verify.** `python3 check_hj.py certificates.json` (about a minute). It first runs four controls (a bad set, a
non-primitive g, a composite p, which must fail, and a row from the paper's Table 1, which must pass), then checks
all twelve certificates and prints `VERDICT: PASS`.

**Limits.** These are lower bounds for single cells only. Larger values may exist for the same cells; we did not
search above these primes exhaustively.
