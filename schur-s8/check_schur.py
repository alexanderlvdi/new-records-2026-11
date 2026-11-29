"""Check that partition_5382.txt splits 1..n into k sum-free classes.

The file is one line of digits: character i (1-based) is the class of the integer i.
Sum-free means no x, y, z in the same class with x + y = z (x = y allowed).
Exact brute force over all pairs, standard library only.

usage: python3 check_schur.py [file] [--negative]
"""
import sys

def check(word):
    n = len(word)
    cls = {}
    for i, c in enumerate(word, 1):
        cls.setdefault(c, []).append(i)
    for c, xs in cls.items():
        s = set(xs)
        for a in range(len(xs)):
            x = xs[a]
            for y in xs[a:]:
                if x + y > n:
                    break
                if x + y in s:
                    return False, len(cls), "class %s has %d + %d = %d" % (c, x, y, x + y)
    return True, len(cls), "ok"

def main():
    path = next((a for a in sys.argv[1:] if not a.startswith("-")), "partition_5382.txt")
    word = open(path).read().strip()
    assert word.isdigit()
    ok, k, why = check("1112")
    print("  control (1,1,1,2) must fail ->", "fail" if not ok else "PASS (bad checker)")
    if ok:
        sys.exit(1)
    ok, k, why = check(word)
    print("  n = %d, classes = %d, sum-free = %s (%s)" % (len(word), k, ok, why))
    if ok and k == 8:
        print("VERDICT: PASS S(8) >= %d" % len(word))
    else:
        print("VERDICT: FAIL"); sys.exit(1)

main()
