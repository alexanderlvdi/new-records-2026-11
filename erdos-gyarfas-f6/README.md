# f(6) <= 8692 (Erdős–Gyárfás)

**Statement.** Let f(k) be the smallest number of vertices in a graph with minimum degree at least 3 that has no
cycle of length 4, 8, ..., 2^k. The Erdős–Gyárfás conjecture says every graph with minimum degree 3 has a cycle
whose length is a power of 2, so no such graph would exist for any k. This folder is about the finite versions:
an explicit graph on 8692 vertices that is cubic (3-regular), simple and connected, with no cycle of length 4, 8, 16,
32 or 64, shows f(6) <= 8692. It does not say anything against the conjecture itself (cycles of length 128 and up are not excluded).

**Previous best.** f(6) <= 10522, Henry, "Improved cubic graph constructions avoiding power-of-two cycle lengths",
Zenodo 10.5281/zenodo.23886385 (v1.0, 3 Nov 2026, not peer reviewed). The abstract says that figure depends on an external
record for a 702-vertex cubic graph of girth 16 that the author did not reconstruct. Before that the bound was 32640,
Garcia, arXiv:2609.04686 (v1, 4 Sep 2026). I read both pages on 28 Nov 2026.

**This result.** 8692 vertices, 13038 edges. The graph is built on a 620-vertex cubic graph of girth 15 (from Royle's cage
tables) with each vertex replaced by a three-terminal gadget: 544 gadgets have 15 vertices and 76 have 7 vertices, in the spirit of
the vertex-replacement construction in Garcia's paper. The choice of gadgets was found by computer search, and the search
is not included here; the finished graph is shipped as is and checked directly. The gadgets contain triangles (2328 in
total), which the statement allows.

**Files.**
- `cert_8692.edges` - the graph ("N M" then one edge per line)
- `cert_8692.blocks` - which of the 620 gadgets each vertex belongs to (needed by the checkers)
- `checker_fk.py` - the main checker (standard library only, exact integers)
- `check_window_independent.py` - a second checker for the same claim, written separately (standard library only, slower)
- `extra/brute.c`, `extra/brute32.c` - brute-force programs that do not use the block argument
- `control_n450.*` - a 450-vertex graph that does contain a 64-cycle, used as a control

**Verify.** `sh verify.sh` (under a minute). It runs the checker (expect `VERDICT: PASS`), checks the graph is simple, cubic and
connected, runs the C programs if gcc is there (no cycle of length 4, 8, 16 or 32 found by plain search), and runs the checker
on the control, which must fail. `FULL=1 sh verify.sh` also runs the second window checker (a few minutes).

**How the checker works.** Every gadget is joined to the rest of the graph by exactly 3 edges at 3 different vertices. A cycle passes
through such a gadget at most once, so it either stays inside one gadget or follows a cycle of the 620-vertex quotient graph, picking up
a path length inside each gadget it crosses. The checker lists all the internal cycle lengths and all the sums along quotient cycles
that could stay at most 64, and fails if 4, 8, 16, 32 or 64 shows up. Lengths 4, 8, 16 (C search) and 32 (C meet-in-the-middle search)
are also checked without the block argument. A direct search for 64-cycles on 8692 vertices is too large, so for 64 (and as a second
opinion for 32) the block argument is what we rely on; it was implemented twice, independently.

An earlier version of this repo had a 9300-vertex graph; it is in the git history.
