#!/usr/bin/env python3
"""Check a bilinear matrix multiplication scheme over the integers.  Standard library only.

File format: first line r, then r lines.  Line t holds n*m integers (a_t, row-major, i*m+j),
then m*p integers (b_t, j*p+k), then n*p integers (c_t, i*p+k).

The scheme is valid for <n,m,p> iff, for every index choice,
    sum_t a_t[i,j] * b_t[j2,k] * c_t[i2,k2] = 1 if (i,j,k) == (i2,j2,k2) else 0.
Equivalently: sum_t x_t y_t z_t reproduces sum_{i,j,k} X[i,j] Y[j,k] Z[i,k].
We expand every term over its non-zero entries into a dictionary of exact integers and
compare it with the target tensor (all 3*12*16 = 576 entries equal to 1, everything else 0).

usage: check_scheme.py scheme.txt n m p
"""
import sys
from collections import defaultdict


def check(path, n, m, p):
    tok = open(path).read().split()
    r = int(tok[0])
    L = n * m + m * p + n * p
    body = tok[1:]
    if len(body) != r * L:
        return False, "expected %d numbers, found %d" % (r * L, len(body))
    vals = [int(x) for x in body]
    acc = defaultdict(int)
    for t in range(r):
        row = vals[t * L:(t + 1) * L]
        a = [(k, v) for k, v in enumerate(row[:n * m]) if v]
        b = [(k, v) for k, v in enumerate(row[n * m:n * m + m * p]) if v]
        c = [(k, v) for k, v in enumerate(row[n * m + m * p:]) if v]
        if not (a and b and c):
            return False, "term %d is zero in one factor" % t
        for ka, va in a:
            for kb, vb in b:
                vab = va * vb
                for kc, vc in c:
                    acc[(ka, kb, kc)] += vab * vc
    want = set()
    for i in range(n):
        for j in range(m):
            for k in range(p):
                want.add((i * m + j, j * p + k, i * p + k))
    bad = 0
    for key in want:
        if acc.get(key, 0) != 1:
            bad += 1
    for key, v in acc.items():
        if key not in want and v != 0:
            bad += 1
    if bad:
        return False, "%d tensor entries are wrong" % bad
    big = max(abs(v) for v in vals)
    return True, "rank %d, coefficients in [-%d, %d], %d tensor entries checked exactly" % (
        r, big, big, n * m * m * p * p * n)


if __name__ == "__main__":
    ok, msg = check(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    print(msg)
    print("VERDICT: PASS" if ok else "VERDICT: FAIL")
    sys.exit(0 if ok else 1)
