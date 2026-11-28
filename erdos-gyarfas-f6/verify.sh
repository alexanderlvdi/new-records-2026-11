#!/bin/sh
# Re-check that the 8692-vertex graph is cubic, connected, and has no cycle of length 4, 8, 16, 32 or 64.
# checker_fk.py always exits 0, so the verdict line is what we test.
# Set FULL=1 to also run the second, independent window checker (a few minutes).
set -e
cd "$(dirname "$0")"
echo "certificate:"
python3 checker_fk.py cert_8692.edges cert_8692.blocks 6 | tee /tmp/_eg.out
grep -q "VERDICT: PASS" /tmp/_eg.out
echo "structure:"
python3 - <<'PY'
t = open("cert_8692.edges").read().split()
n, m = int(t[0]), int(t[1])
adj = [set() for _ in range(n)]
for i in range(m):
    a, b = int(t[2 + 2 * i]), int(t[3 + 2 * i])
    assert a != b and b not in adj[a]
    adj[a].add(b); adj[b].add(a)
seen = {0}; st = [0]
while st:
    v = st.pop()
    for w in adj[v]:
        if w not in seen:
            seen.add(w); st.append(w)
print("  vertices", n, "edges", m, "reachable from 0:", len(seen), "degrees:", sorted({len(a) for a in adj}))
assert len(seen) == n and {len(a) for a in adj} == {3} and m == 3 * n // 2
PY
if command -v gcc >/dev/null 2>&1; then
  echo "second check without the block argument (C brute force, lengths 3..16, then exactly 32):"
  gcc -O2 -o /tmp/_brute extra/brute.c && gcc -O2 -o /tmp/_brute32 extra/brute32.c
  /tmp/_brute cert_8692.edges | grep -E "length (4|8|16):"
  /tmp/_brute32 cert_8692.edges 16 | tail -2
  rm -f /tmp/_brute /tmp/_brute32
fi
if [ "${FULL:-0}" = 1 ]; then
  echo "independent window checker:"
  python3 check_window_independent.py cert_8692.edges cert_8692.blocks 6 | tail -3 | tee /tmp/_eg3.out
  grep -q "VERDICT: PASS" /tmp/_eg3.out
fi
echo "control (a 450-vertex graph with a 64-cycle, must FAIL):"
python3 checker_fk.py control_n450.edges control_n450.blocks 6 | tee /tmp/_eg2.out
grep -q "VERDICT: FAIL" /tmp/_eg2.out
rm -f /tmp/_eg.out /tmp/_eg2.out /tmp/_eg3.out
