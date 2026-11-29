# Schur number S(8) >= 5382

**Statement.** S(k) is the largest n such that 1..n can be split into k classes with no class containing x, y and
x + y (x = y allowed). The file here is such a split of 1..5382 into 8 classes, so S(8) >= 5382.

**Previous best.** S(8) >= 5372, from arXiv:2610.31362 (Corollary 2), read on 29 Nov 2026.

**Method.** The width-10 template of arXiv:2607.15034 (Table II), applied to McKenna's 538-element six-colouring of
1..538 instead of the 537 base used before, which gives 10 * 538 + 2 = 5382. So this is a new base inside a
published template, not a new template. The checker does not need the base or the template to be right: it only
reads the finished partition.

**Checking.** `check_schur.py` reads `partition_5382.txt` (character i is the class of integer i) and tests every
pair in every class by brute force. It also runs a control that must fail. `verify.sh` additionally damages one
entry and makes sure the checker rejects it.

**Not checked here.** McKenna's base result S(6) >= 538 (a Zenodo preprint, not peer reviewed) and its Lean proof.
The S(8) bound does not depend on them, since the partition is checked directly.
