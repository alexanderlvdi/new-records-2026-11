#!/usr/bin/env python3
"""Check that two F2 matrices describe the same phase polynomial.  Standard library only.

A matrix P (r rows, n columns) stands for the phase polynomial f(x) = sum_j <p_j, x> over F2,
one row per T gate.  Two matrices give the same Clifford+T operator up to Clifford gates
when they have the same coefficient tensor

    S(P)[a][b][c] = sum_j P[j][a] P[j][b] P[j][c]  (mod 2),   all ordered triples, diagonals included
                                                              (Eq. 5 of arXiv:2603.29894).

The T-count of a matrix is its number of rows once duplicate rows (which cancel mod 2) and
zero rows are gone; we also require that to hold, so the row count is the real T-count.

usage: check_tcount.py reference.txt candidate.txt [expected_rows]
Files hold one row per line as a string of 0/1.
"""
import sys


def load(path):
    rows = []
    for line in open(path):
        s = line.strip()
        if s:
            if set(s) - {"0", "1"}:
                raise SystemExit("bad row in %s: %r" % (path, s))
            rows.append(s)
    n = {len(s) for s in rows}
    if len(n) != 1:
        raise SystemExit("rows of different length in %s" % path)
    return rows, n.pop()


def tensor(rows, n):
    # column bitmasks: bit j of col[a] is P[j][a]; then S[a][b][c] = parity(popcount(col[a]&col[b]&col[c]))
    col = [0] * n
    for j, s in enumerate(rows):
        for a, ch in enumerate(s):
            if ch == "1":
                col[a] |= 1 << j
    ones = set()
    for a in range(n):
        for b in range(n):
            ab = col[a] & col[b]
            for c in range(n):
                if bin(ab & col[c]).count("1") & 1:
                    ones.add((a, b, c))
    return ones


def main():
    ref, n1 = load(sys.argv[1])
    cand, n2 = load(sys.argv[2])
    ok = True
    if n1 != n2:
        print("different number of columns: %d vs %d" % (n1, n2))
        return 1
    if len(set(cand)) != len(cand):
        print("candidate has repeated rows"); ok = False
    if any(set(s) == {"0"} for s in cand):
        print("candidate has a zero row"); ok = False
    print("reference: %d rows, candidate: %d rows, %d columns" % (len(ref), len(cand), n1))
    t1, t2 = tensor(ref, n1), tensor(cand, n1)
    print("non-zero tensor entries: reference %d, candidate %d, differing %d" % (len(t1), len(t2), len(t1 ^ t2)))
    if t1 != t2:
        ok = False
    if len(sys.argv) > 3 and len(cand) != int(sys.argv[3]):
        print("expected %s rows" % sys.argv[3]); ok = False
    print("VERDICT: PASS" if ok else "VERDICT: FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
