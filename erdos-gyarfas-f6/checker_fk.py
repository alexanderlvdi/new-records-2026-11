# Frozen checker 1 for f(k) certificates: G cubic with NO cycle of length 2^j, 2 <= j <= K.
# Input: G.edges ("N M" then M lines "a b") and G.blocks ("vertex block"), K. Standard library only, exact.
# Method (window lemma, proved here): if every block induces a subgraph joined to the rest by exactly 3 edges at 3
# distinct vertices, a cycle meeting two blocks enters/leaves each block it meets exactly once (a block has only 3
# outgoing edges, a visit uses 2), so it lies in one block or projects to a cycle x1..xl of the quotient B and has
# length l + sum s_i, s_i a simple path length inside block x_i between the two used ports; conversely all such sums
# occur. So: check internal cycle lengths of every block and the exact Minkowski sums over all quotient cycles with
# l + l*min_s <= 2^K (longer quotient cycles give length > 2^K). Prints VERDICT: PASS / FAIL.
import sys
from collections import defaultdict, deque
def main(fe, fb, K):
    T = {2 ** j for j in range(2, K + 1)}; TOP = 2 ** K
    t = open(fe).read().split(); N, M = int(t[0]), int(t[1])
    E = [(int(t[2 + 2 * i]), int(t[3 + 2 * i])) for i in range(M)]
    adj = defaultdict(set)
    for a, b in E:
        if a == b or b in adj[a]: return 'FAIL', 'loop or multi-edge'
        adj[a].add(b); adj[b].add(a)
    if len(adj) != N or any(len(adj[v]) != 3 for v in range(N)): return 'FAIL', 'not cubic'
    blk = {}
    for line in open(fb):
        v, b = map(int, line.split()); blk[v] = b
    mem = defaultdict(list)
    for v in range(N): mem[blk[v]].append(v)
    S = {}; qadj = defaultdict(dict); smin = 10 ** 9; cache = {}
    for b, vs in mem.items():
        out = [(v, w) for v in vs for w in adj[v] if blk[w] != b]
        if len(out) != 3 or len({v for v, _ in out}) != 3: return 'FAIL', f'block {b} not a 3-port gadget'
        vs = sorted(vs); idx = {v: i for i, v in enumerate(vs)}  # exact labelled-structure cache key (sound)
        key = (tuple(sorted((idx[a], idx[c]) for a in vs for c in adj[a] if c in idx)), tuple(sorted(idx[v] for v, _ in out)))
        if key in cache:
            spec_i, paths_i = cache[key]
            if spec_i & T: return 'FAIL', f'block {b} has internal cycle lengths {sorted(spec_i & T)}'
            for v, w in out:
                if blk[w] in qadj[b]: return 'FAIL', 'quotient has multi-edge'
                qadj[b][blk[w]] = v
            for (p, q), st in paths_i.items(): S[(b, vs[p], vs[q])] = st; smin = min(smin, min(st))
            continue
        vset = set(vs); spec = set(); paths = defaultdict(set)
        def dfs(s, v, d, seen, ports):
            for w in adj[v]:
                if w not in vset: continue
                if w == s and d >= 3: spec.add(d)
                if w in seen: continue
                if w in ports and w != s: paths[(s, w)].add(d)
                seen.add(w); dfs(s, w, d + 1, seen, ports); seen.discard(w)
        ports = {v for v, _ in out}
        for s in vs: dfs(s, s, 1, {s}, ports if s in ports else set())
        if spec & T: return 'FAIL', f'block {b} has internal cycle lengths {sorted(spec & T)}'
        for v, w in out:
            if blk[w] in qadj[b]: return 'FAIL', 'quotient has multi-edge'
            qadj[b][blk[w]] = v
        for (p, q), st in paths.items(): S[(b, p, q)] = st; smin = min(smin, min(st))
        cache[key] = (spec, {(idx[p], idx[q]): st for (p, q), st in paths.items()})
    LMAX = TOP // (1 + smin)
    nb = sorted(mem); dist_cache = {}
    def bfs(s):
        d = {s: 0}; dq = deque([s])
        while dq:
            x = dq.popleft()
            for y in qadj[x]:
                if y not in d: d[y] = d[x] + 1; dq.append(y)
        return d
    ncyc = 0
    for s in nb:
        ds = bfs(s); path = [s]
        def go(x):
            nonlocal ncyc
            for y in qadj[x]:
                if y == s and len(path) >= 3 and path[1] < path[-1]:
                    ncyc += 1; l = len(path); reach = {l}
                    for i in range(l):
                        xb, pr, nx = path[i], path[i - 1], path[(i + 1) % l]
                        st = S[(xb, qadj[xb][pr], qadj[xb][nx])] if (xb, qadj[xb][pr], qadj[xb][nx]) in S else S[(xb, qadj[xb][nx], qadj[xb][pr])]
                        reach = {r + z for r in reach for z in st if r + z <= TOP}
                    if reach & T: return f'quotient cycle {path} gives lengths {sorted(reach & T)}'
                    continue
                if y <= s or y in path or len(path) >= LMAX or ds.get(y, 10 ** 9) > LMAX - len(path): continue
                path.append(y); r = go(y); path.pop()
                if r: return r
            return None
        r = go(s)
        if r: return 'FAIL', r
    return 'PASS', f'N={N} blocks={len(mem)} smin={smin} quotient cycles checked (len<={LMAX})={ncyc}'
v, why = main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
print(why); print('VERDICT:', v)
