# Build the H15 vertex-replacement of a cubic base with a given orientation (Garcia arXiv:2609.04686, Sec.3-5).
# usage: expand.py base.edges base.orient out_prefix   -> out_prefix.edges (expanded graph) + out_prefix.blocks
# search-kind: check
# why: deterministic construction of the certificate object
import sys
be, bo, out = sys.argv[1], sys.argv[2], sys.argv[3]
L = open(be).read().split(); n, m = int(L[0]), int(L[1])
E = [(int(L[2 + 2 * i]), int(L[3 + 2 * i])) for i in range(m)]
adj = {x: [] for x in range(n)}
for u, v in E: adj[u].append(v); adj[v].append(u)
uedge = {}
for line in open(bo):
    x, y = map(int, line.split()); uedge[x] = y
assert len(uedge) == n and all(uedge[x] in adj[x] for x in range(n))
# H7 local labels u,v,w,a,b,c,d = 0..6 ; edges va,ab,bw,cv,wd,ac,cu,ud,db
H7 = [(1, 3), (3, 4), (4, 2), (5, 1), (2, 6), (3, 5), (5, 0), (0, 6), (6, 4)]
# H15 local labels: A = 0..6, B = 7..13, z = 14 ; edges vA-vB, wA-z, z-wB ; attachments u=z, v=uB, w=uA
H15 = [(a, b) for a, b in H7] + [(a + 7, b + 7) for a, b in H7] + [(1, 8), (2, 14), (14, 9)]
ATT = {'u': 14, 'v': 7, 'w': 0}
edges = []
port = {}  # (x, neighbour y) -> global vertex of copy x facing y
for x in range(n):
    base = 15 * x
    edges += [(base + a, base + b) for a, b in H15]
    others = sorted(y for y in adj[x] if y != uedge[x])
    port[(x, uedge[x])] = base + ATT['u']; port[(x, others[0])] = base + ATT['v']; port[(x, others[1])] = base + ATT['w']
for u, v in E: edges.append((port[(u, v)], port[(v, u)]))
with open(out + '.edges', 'w') as f:
    f.write(f"{15 * n} {len(edges)}\n"); f.writelines(f"{a} {b}\n" for a, b in edges)
with open(out + '.blocks', 'w') as f:
    f.writelines(f"{g} {g // 15}\n" for g in range(15 * n))
print('expanded graph:', 15 * n, 'vertices', len(edges), 'edges ->', out + '.edges')
