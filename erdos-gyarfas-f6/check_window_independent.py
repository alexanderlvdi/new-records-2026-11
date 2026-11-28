#!/usr/bin/env python3
"""Independent checker #2 for the claim f(6) <= N (verify 108), written by the verifier from the statement.

Statement checked: G simple, cubic, N vertices, and NO cycle of length 4, 8, 16, 32 or 64.
Method (window decomposition, re-derived here, NOT copied from f6/checker_fk.py):
  * the graph is given with a partition into blocks; every block must be a 3-port gadget
    (exactly 3 edges leave it, at 3 distinct vertices, to 3 distinct blocks = quotient simple);
  * any cycle lies inside one block, or visits a set of blocks each exactly once (a block has only
    3 outgoing edges and a visit uses 2), i.e. it projects to a simple cycle of the quotient with
    length = (#quotient edges) + sum of internal port-to-port path lengths;
  * cycles of length <= 64 need l*(1+smin) <= 64 for quotient length l, so only quotient cycles
    with l <= 64 // (1+smin) need enumeration (smin = min internal port-to-port path length).
No caching, no distance pruning; internal paths and cycles by plain exhaustive DFS in each block.

usage: indep_window.py G.edges G.blocks K        (forbidden lengths 2^j, 2<=j<=K)
prints lines and a final 'VERDICT: PASS' or 'VERDICT: FAIL (...)'. Exit 0 on PASS, 1 on FAIL, 2 on unhandled input.
"""
import sys
from collections import defaultdict


def fail(msg):
    print(f"FAIL-DETAIL: {msg}")
    print("VERDICT: FAIL")
    sys.exit(1)


def main():
    ef, bf, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
    forb = {2 ** j for j in range(2, K + 1)}
    top = 2 ** K

    tok = open(ef).read().split()
    N, M = int(tok[0]), int(tok[1])
    if len(tok) != 2 + 2 * M:
        fail("edge file length mismatch")
    adj = defaultdict(set)
    for i in range(M):
        a, b = int(tok[2 + 2 * i]), int(tok[3 + 2 * i])
        if a == b or not (0 <= a < N and 0 <= b < N):
            fail("loop or vertex out of range")
        if b in adj[a]:
            fail("multi-edge")
        adj[a].add(b)
        adj[b].add(a)
    if len(adj) != N or any(len(adj[v]) != 3 for v in range(N)):
        fail("not cubic on N vertices")
    print(f"graph: N={N} M={M} cubic simple OK")

    blk = [None] * N
    for line in open(bf):
        p = line.split()
        if not p:
            continue
        v, b = int(p[0]), int(p[1])
        if blk[v] is not None:
            fail(f"vertex {v} in two blocks")
        blk[v] = b
    if any(x is None for x in blk):
        fail("unassigned vertex")
    members = defaultdict(list)
    for v in range(N):
        members[blk[v]].append(v)
    sizes = defaultdict(int)
    for b, vs in members.items():
        sizes[len(vs)] += 1
    print(f"blocks: {len(members)} sizes {dict(sorted(sizes.items()))}")

    ports = {}  # block -> {neighbour block: port vertex inside block}
    for b, vs in members.items():
        out = [(v, w) for v in vs for w in adj[v] if blk[w] != b]
        if len(out) != 3 or len({v for v, _ in out}) != 3:
            fail(f"block {b} is not a 3-port gadget (out-edges={len(out)})")
        nbrs = [blk[w] for _, w in out]
        if len(set(nbrs)) != 3:
            fail(f"block {b}: quotient multi-edge")
        ports[b] = {blk[w]: v for v, w in out}

    # exhaustive internal analysis of each block: cycles, and port-to-port path lengths
    S = {}           # (b, p, q) -> set of path lengths in edges, p != q ports of b
    smin = 10 ** 9
    internal_lengths = set()
    for b, vs in members.items():
        vset = set(vs)
        iadj = {v: [w for w in adj[v] if w in vset] for v in vs}
        pset = set(ports[b].values())
        for s in vs:
            # DFS over simple paths starting at s; every return to s is an internal cycle
            path = [s]
            onp = {s}

            def dfs(x, d):
                for y in iadj[x]:
                    if y == s:
                        if d + 1 >= 3:
                            internal_lengths.add(d + 1)
                        continue
                    if y in onp:
                        continue
                    if s in pset and y in pset:
                        S.setdefault((b, s, y), set()).add(d + 1)
                    onp.add(y)
                    path.append(y)
                    dfs(y, d + 1)
                    path.pop()
                    onp.discard(y)

            dfs(s, 0)
    bad_internal = sorted(internal_lengths & forb)
    if bad_internal:
        fail(f"internal block cycles of forbidden lengths {bad_internal}")
    print(f"internal block cycle lengths seen: {sorted(internal_lengths)} (none forbidden)")
    for (b, p, q), st in S.items():
        smin = min(smin, min(st))
    print(f"smin (min internal port-to-port path length) = {smin}")
    if smin < 1:
        fail("zero-length port path")
    Lmax = top // (1 + smin)
    print(f"quotient cycles enumerated up to length Lmax = {Lmax} (top={top})")

    qadj = {b: set(ports[b].keys()) for b in members}
    for b in members:
        for c in qadj[b]:
            if b not in qadj[c]:
                fail("quotient not symmetric")

    ncyc = 0
    blocks_sorted = sorted(members)
    for s in blocks_sorted:
        # enumerate simple cycles in the quotient whose minimum block is s
        path = [s]

        def walk(x):
            global_count = 0
            for y in qadj[x]:
                if y == s and len(path) >= 3 and path[1] < path[-1]:
                    yield list(path)
                    continue
                if y <= s or y in path or len(path) >= Lmax:
                    continue
                path.append(y)
                yield from walk(y)
                path.pop()

        for cyc in walk(s):
            ncyc += 1
            l = len(cyc)
            reach = {l}
            for i in range(l):
                b = cyc[i]
                p = ports[b][cyc[i - 1]]
                q = ports[b][cyc[(i + 1) % l]]
                st = S[(b, p, q)] if (b, p, q) in S else S[(b, q, p)]
                reach = {r + z for r in reach for z in st if r + z <= top}
                if not reach:
                    break
            hit = sorted(reach & forb)
            if hit:
                fail(f"quotient cycle {cyc} realises forbidden lengths {hit}")
    print(f"quotient cycles checked: {ncyc}")
    print(f"PASS-SUMMARY: N={N} no cycle of length {sorted(forb)} (indep window method)")
    print("VERDICT: PASS")


if __name__ == "__main__":
    main()
