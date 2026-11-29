#!/usr/bin/env python3
"""Check a balanced k-way hypergraph partition (standard library, exact arithmetic).

usage: check_hgp.py GRAPH.hgr[.gz] PART k eps expected_cut

GRAPH is in hMetis format (header: #hyperedges #vertices [fmt]).  PART has one block id
(0..k-1) per line, one line per vertex.  eps is the balance tolerance in percentage points:
every block weight must lie between (100/k - eps)% and (100/k + eps)% of the total vertex
weight (both bounds, checked with fractions).  The cut is the total weight of the hyperedges
that touch more than one block.  Exit 0 only if the partition is legal and its cut equals
expected_cut.  A built-in control moves all of block 0 into block 1 and must be rejected.
"""
import gzip
import sys
from fractions import Fraction


def read_hgr(path):
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rt") as f:
        rows = [ln.split() for ln in f if ln.strip() and not ln.startswith("%")]
    hdr = [int(x) for x in rows[0]]
    ne, nv = hdr[0], hdr[1]
    fmt = hdr[2] if len(hdr) > 2 else 0
    ew, edges = [], []
    for r in rows[1:1 + ne]:
        t = [int(x) for x in r]
        if fmt % 10 == 1:
            ew.append(t[0])
            t = t[1:]
        else:
            ew.append(1)
        edges.append([v - 1 for v in t])
    vw = [int(r[0]) for r in rows[1 + ne:1 + ne + nv]] if fmt >= 10 else [1] * nv
    assert len(edges) == ne and len(vw) == nv, "malformed graph file"
    return nv, vw, ew, edges


def evaluate(graph, assign, k, eps):
    """return (legal, cut, block_weights)"""
    nv, vw, ew, edges = graph
    if len(assign) != nv or any(a < 0 or a >= k for a in assign):
        return False, None, None
    blk = [0] * k
    for v, a in enumerate(assign):
        blk[a] += vw[v]
    total = sum(vw)
    lo = (Fraction(100, k) - eps) * total / 100
    hi = (Fraction(100, k) + eps) * total / 100
    legal = all(lo <= b <= hi for b in blk)
    cut = sum(w for w, e in zip(ew, edges) if any(assign[v] != assign[e[0]] for v in e))
    return legal, cut, blk


def main():
    hgr, part, k = sys.argv[1], sys.argv[2], int(sys.argv[3])
    eps, want = Fraction(sys.argv[4]), int(sys.argv[5])
    graph = read_hgr(hgr)
    with open(part) as f:
        assign = [int(x) for x in f.read().split()]
    legal, cut, blk = evaluate(graph, assign, k, eps)
    print(f"  vertices={graph[0]} hyperedges={len(graph[3])} k={k} eps={eps} blocks={blk} cut={cut} legal={legal}")
    bad, _, _ = evaluate(graph, [1 if a == 0 else a for a in assign], k, eps)
    if bad:
        print("  CONTROL FAILED: unbalanced partition accepted")
        sys.exit(2)
    print("  control (block 0 merged into block 1) rejected")
    if not legal or cut != want:
        print(f"  REJECT: legal={legal} cut={cut} expected={want}")
        sys.exit(1)
    print(f"  ACCEPT: legal partition with cut {cut}")


main()
