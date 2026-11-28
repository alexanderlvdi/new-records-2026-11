# T-count 47 for the GF(2^5) multiplier (Vandaele branch)

**Statement.** A phase polynomial over F2 is a matrix with one row per T gate. `P0_gf25_98x15.txt` is the
98-row, 15-column matrix for the GF(2^5) multiplier (the "initial T-count V" instance of the paper below).
`tcount47_gf25_47x15.txt` has 47 rows and gives the same cubic coefficient tensor
S(P)[a][b][c] = sum_j P[j][a] P[j][b] P[j][c] mod 2 (all ordered triples, diagonals included; Eq. 5 of the paper),
so it gives the same Clifford+T operator up to Clifford gates with 47 T gates.

**Previous best.** 49, from Table I of Fisher et al., "LLM-Guided Evolutionary Search for Algebraic T-Count
Optimization", arXiv:2603.29894 (v2, 18 Aug 2026), column "This work (V)", GF(2^5) row: `49 down 26`. The paper
compares within a branch (V or K), so 49 is the number to compare with here. The K branch (59 in the same
table) and the AlphaTensor Quantum entry (59) are different starting tensors and are not compared. I re-read the
row in v2 on 28 Nov 2026.

**Caveats.**
- `P0_gf25_98x15.txt` was generated from the VarTodd repository's own GF(2^m) decomposition code (github.com/DanilkaFish/VarTodd); for m = 4..10 that code gives row counts 56, 98, 132, 164, 189, 320, 334, matching the paper's "initial T-count V" column. The checker here compares against the matrix file, so it trusts that file is the paper's instance.
- 47 is not shown to be minimal. The only lower bound I have is the flat rank 15.
- The search that produced the 47-row matrix is not included; only the result and its check are.

**Verify.** `sh verify.sh` (a second or two). `check_tcount.py` builds both tensors with integer arithmetic (240
non-zero entries each), requires the 47 rows to be distinct and non-zero, and compares them. It also runs a copy
with one bit flipped, which must fail.
