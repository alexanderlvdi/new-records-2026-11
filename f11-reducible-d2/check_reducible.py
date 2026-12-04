#!/usr/bin/env python3
"""Check a non-mid-point reducible set in F_p^d (standard library, exact integers).

usage: python3 check_reducible.py p d FILE MIN_SIZE
FILE: one point per line: d coordinates in [0,p), then an integer weight.
A set S is reducible when repeatedly deleting the points that are not the
midpoint (x+z)/2 of two distinct remaining points empties S.  The weights are a
second witness: 2*w(y) < w(x)+w(z) whenever y is the midpoint of distinct x, z
in S.  Both tests must pass.  The checker also runs a control that must fail
(a full line of F_p, where every point is a midpoint, so nothing can be peeled).
"""
import sys
from itertools import combinations


def load(path, p, d):
    pts = {}
    for ln in open(path):
        t = ln.split()
        if not t:
            continue
        if len(t) != d + 1:
            raise ValueError("bad line: " + ln)
        c = tuple(int(v) for v in t[:d])
        if any(v < 0 or v >= p for v in c):
            raise ValueError("coordinate out of range: " + ln)
        if c in pts:
            raise ValueError("duplicate point %s" % (c,))
        pts[c] = int(t[d])
    return pts


def mid(x, z, p):
    h = (p + 1) // 2
    return tuple(((a + b) * h) % p for a, b in zip(x, z))


def weights_ok(pts, p):
    for x, z in combinations(pts, 2):
        y = mid(x, z, p)
        if y in pts and not 2 * pts[y] < pts[x] + pts[z]:
            return False
    return True


def peel_empties(pts, p):
    rem = set(pts)
    while rem:
        mids = {mid(x, z, p) for x, z in combinations(rem, 2)}
        keep = {q for q in rem if q in mids}
        if keep == rem:
            return False
        rem = keep
    return True


def control(p, d):
    pts = {tuple([i] + [0] * (d - 1)): 0 for i in range(p)}
    return not peel_empties(pts, p)


def main():
    p, d, path, need = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    if not control(p, d):
        print("control failed to fail: checker broken")
        return 2
    print("control (full line of F_%d) rejected, as it should be" % p)
    try:
        pts = load(path, p, d)
    except ValueError as e:
        print("REJECT", e)
        return 1
    a, b = weights_ok(pts, p), peel_empties(pts, p)
    print("size %d  weight test %s  peel test %s" % (len(pts), a, b))
    if a and b and len(pts) >= need:
        print("PASS reducible set of size %d in F_%d^%d" % (len(pts), p, d))
        return 0
    print("REJECT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
