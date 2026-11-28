# f(6) <= 9300 (Erdős–Gyárfás)

**Statement.** Let f(k) be the smallest number of vertices in a graph with minimum degree at least 3 that has no
cycle of length 4, 8, ..., 2^k. The Erdős–Gyárfás conjecture says every graph with minimum degree 3 has a cycle
whose length is a power of 2, so no such graph would exist for any k. This folder is about the finite versions:
an explicit graph on 9300 vertices that is cubic (3-regular) and has no cycle of length 4, 8, 16, 32 or 64
shows f(6) <= 9300. It does not say anything against the conjecture itself.

**Previous best.** f(6) <= 32640, Garcia, "Small graphs without power-of-two cycles", arXiv:2609.04686 (v1,
4 Sep 2026), which gets it from the general bound f(k) <= 15 x (smallest known cubic graph of girth 2^(k-2)+1)
(a girth-17 graph on 2176 vertices for k = 6). I read the arXiv page again on 28 Nov 2026 and it still lists
only v1. I also saw a Zenodo record (Henry, 10.5281/zenodo.23886385) that is said to give f(6) <= 10522; I could
only read its abstract, which does not mention f(6), so I can't confirm it. If it is right, 9300 is still smaller.

**This result.** 9300 vertices, 13950 edges. Each vertex of a 620-vertex cubic graph of girth 15 (from Royle's
cage tables) is replaced by a 15-vertex gadget, using the vertex-replacement construction from Garcia's paper
and an orientation of the base graph (one chosen neighbour per vertex) that I found by computer search. Garcia's
general theorem would need a girth-17 base graph; here a smaller girth-15 base works, and the checker below
verifies the finished graph directly instead of relying on a theorem.

**Files.**
- `cert_g15_620_6.edges` - the graph ("N M" then one edge per line)
- `cert_g15_620_6.blocks` - which of the 620 gadgets each vertex belongs to (needed by the checker)
- `g15_620.edges`, `g15_620.orient`, `expand.py` - the base graph, the orientation, and the script that builds the two files above
- `checker_fk.py` - the checker (standard library only, exact integers)
- `extra/brute.c`, `extra/brute32.c` - separate brute-force programs that do not use the block argument

**Verify.** `sh verify.sh` (a few seconds). It rebuilds the graph from the base graph and compares byte for byte,
runs the checker (expect `VERDICT: PASS`), checks the graph is cubic and connected, runs the C programs if gcc is
there (no cycles of length 4, 8, 16 or 32, found by plain search), and runs the checker on a graph that has to fail.

**How the checker works.** Every gadget is joined to the rest of the graph by exactly 3 edges at 3 different
vertices. A cycle passes through such a gadget at most once, so it either stays inside one gadget or follows a
cycle of the 620-vertex quotient graph, picking up a path length inside each gadget it crosses. The checker lists
all the internal cycle lengths and all the sums along quotient cycles that could stay at most 64, and fails if
4, 8, 16, 32 or 64 shows up. The 4/8/16/32 cases were also confirmed by the C programs. A direct search for
64-cycles on 9300 vertices is too large, so for 64 the block argument is what we rely on.
