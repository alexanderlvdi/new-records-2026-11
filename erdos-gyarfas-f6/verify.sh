#!/bin/sh
# Re-check that the 9300-vertex graph is cubic and has no cycle of length 4, 8, 16, 32 or 64.
# (checker_fk.py always exits 0, so the verdict line is what we test.)
set -e
cd "$(dirname "$0")"
echo "rebuilding the graph from the 620-vertex base graph and comparing:"
python3 expand.py g15_620.edges g15_620.orient /tmp/_g9300
cmp /tmp/_g9300.edges cert_g15_620_6.edges && cmp /tmp/_g9300.blocks cert_g15_620_6.blocks && echo "  identical"
echo "certificate:"
python3 checker_fk.py cert_g15_620_6.edges cert_g15_620_6.blocks 6 | tee /tmp/_eg.out
grep -q "VERDICT: PASS" /tmp/_eg.out
echo "connectivity:"
python3 - <<'PY'
t = open("cert_g15_620_6.edges").read().split()
n, m = int(t[0]), int(t[1])
adj = [[] for _ in range(n)]
for i in range(m):
    a, b = int(t[2 + 2 * i]), int(t[3 + 2 * i])
    adj[a].append(b); adj[b].append(a)
seen = {0}; st = [0]
while st:
    v = st.pop()
    for w in adj[v]:
        if w not in seen:
            seen.add(w); st.append(w)
print("  vertices", n, "edges", m, "reachable from 0:", len(seen), "degrees:", sorted({len(a) for a in adj}))
assert len(seen) == n and {len(a) for a in adj} == {3}
PY
if command -v gcc >/dev/null 2>&1; then
  echo "second check without the block argument (C brute force, lengths 3..16, then exactly 32):"
  gcc -O2 -o /tmp/_brute extra/brute.c && gcc -O2 -o /tmp/_brute32 extra/brute32.c
  /tmp/_brute cert_g15_620_6.edges | grep -E "length (4|8|16):"
  /tmp/_brute32 cert_g15_620_6.edges 16 | tail -2
  rm -f /tmp/_brute /tmp/_brute32
fi
echo "control (K4 with each vertex replaced by the same gadget, must FAIL):"
printf '4 6\n0 1\n0 2\n0 3\n1 2\n1 3\n2 3\n' > /tmp/_k4.edges
printf '0 1\n1 2\n2 3\n3 0\n' > /tmp/_k4.orient
python3 expand.py /tmp/_k4.edges /tmp/_k4.orient /tmp/_k4x > /dev/null
python3 checker_fk.py /tmp/_k4x.edges /tmp/_k4x.blocks 6 | tee /tmp/_eg2.out
grep -q "VERDICT: FAIL" /tmp/_eg2.out
rm -f /tmp/_g9300.* /tmp/_k4* /tmp/_eg.out /tmp/_eg2.out
