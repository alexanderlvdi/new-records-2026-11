# Reducible progression-free set of size 40 in F_11^2

**Statement.** A set S in F_p^d is non-mid-point reducible if, after repeatedly deleting every point that is not the
midpoint of two distinct remaining points, nothing is left. Such a set contains no three-term progression, and its
size gives the rate |S|^(1/d) used in lower bounds for progression-free sets. The file `set_40.txt` is a reducible
set with 40 points in F_11^2 (rate sqrt(40) = 6.3246). Each line holds the two coordinates and an integer weight.

**Previous best.** 36 points, the product D x D with D = {0,...,5}, rate 6, built from the digit set of Elsholtz,
Klahn and Lipnik (arXiv:2211.02588). I read this value in the problem notes of my own earlier run and reproduced
that 36-point set with the checker; I did not find a larger set for F_11^2 in the papers I looked at
(arXiv:2211.02588, arXiv:2401.12802, and arXiv:2611.40206 Table 1, which lists constants for sets in the torus and
no discrete value for p = 11). Read on 3 Dec 2026. A larger set may exist that I have not seen.

**Method.** An exact CP-SAT model of the weighted condition (a weight on each point, strict inequality
2 w(y) < w(x) + w(z) on every midpoint triple), solved with the Z_11^2 symmetry broken, with sizes 37, 38 and 39
solved in turn. The size 40 set came from a local search in a neighbouring run and was then checked.

**Checking.** `check_reducible.py` uses only the standard library and exact integers. It reads `set_40.txt` and
tests two things: every midpoint triple obeys the weight inequality, and the greedy peeling empties the set. Both
must hold and the size must be at least 40. It first runs a control that must fail, a full line of F_11, where
every point is a midpoint. `verify.sh` also feeds a copy with one weight changed and a copy with one point removed,
and both must be rejected.

**Not checked.** That no larger reducible set in F_11^2 is known. That the weights are the only proof of
reducibility needed: the peeling test is the definition, the weights are a second witness. Nothing here lifts the
set to higher dimensions or to integers.
