#!/usr/bin/env python3
"""Check the Hales-Jewett lower-bound certificates in certificates.json.

Each certificate is (r, p, g, S).  The claim HJ(t, r) >= p + 1 (t = |S|) follows from
Proposition 3 of arXiv:2611.22205 (Mouhib) once these hold:

  * p is prime and r divides p - 1
  * g is a primitive root mod p
  * S is a set of t distinct residues mod p whose integer weights have both parities
  * condition (R): for every y in F_p, the shifted set y + S (zero removed) meets at
    least two classes of the colouring chi(x) = ind_g(x) mod r

This script tests exactly those conditions with integer arithmetic.  It does not build
the colouring of [t]^p itself (that has p coordinates, far too big to write down); it
checks the criterion from the paper.

usage:  python3 check_hj.py [certificates.json]      check all certificates
        python3 check_hj.py --selftest               run the failing controls
Exit status is 0 only if everything passed.
"""
import json
import sys


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime_factors(n):
    out, q = set(), 2
    while q * q <= n:
        while n % q == 0:
            out.add(q)
            n //= q
        q += 1
    if n > 1:
        out.add(n)
    return out


def check(r, p, g, S):
    """Return (ok, message)."""
    if not is_prime(p):
        return False, "p is not prime"
    if (p - 1) % r:
        return False, "r does not divide p-1"
    if not (1 < g < p) or any(pow(g, (p - 1) // q, p) == 1 for q in prime_factors(p - 1)):
        return False, "g is not a primitive root"
    Sm = [s % p for s in S]
    if len(set(Sm)) != len(Sm):
        return False, "S has repeated residues mod p"
    if len({s % 2 for s in S}) < 2:
        return False, "weights all have the same parity"
    ind = bytearray(p)     # ind[x] = (discrete log of x base g) mod r; ind[0] unused
    x = 1
    for e in range(p - 1):
        ind[x] = e % r
        x = x * g % p
    for y in range(p):
        seen = set()
        for s in Sm:
            z = (y + s) % p
            if z:
                seen.add(ind[z])
                if len(seen) >= 2:
                    break
        if len(seen) < 2:
            return False, "condition (R) fails at y=%d" % y
    return True, "ok"


def selftest():
    bad = 0
    controls = [
        ("r=2 p=13 S={0,1,2,3} (must fail)", (2, 13, 2, [0, 1, 2, 3]), False),
        ("g=3 is not primitive mod 13 (must fail)", (2, 13, 3, [0, 1, 2, 3]), False),
        ("p=15 not prime (must fail)", (2, 15, 2, [0, 1, 2, 3]), False),
        # row (5,6) of Table 1 in arXiv:2611.22205: HJ(5,6) >= 34034, should pass
        ("paper row (5,6), p=34033 (must pass)", (6, 34033, 7, [0, 1, 654, 7769, 23051]), True),
    ]
    for name, args, want in controls:
        got, msg = check(*args)
        flag = "ok " if got == want else "BAD"
        if got != want:
            bad += 1
        print("  control %s %s -> %s (%s)" % (flag, name, "pass" if got else "fail", msg))
    return bad == 0


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    path = next((a for a in sys.argv[1:] if not a.startswith("-")), "certificates.json")
    certs = json.load(open(path))
    allok = True
    print("controls:")
    allok &= selftest()
    print("certificates:")
    for c in certs:
        r, p, g, S = c["r"], c["p"], c["g"], c["S"]
        ok, msg = check(r, p, g, S)
        if ok and c["claimed"] != p + 1:
            ok, msg = False, "claimed bound %d != p+1" % c["claimed"]
        if ok and len(S) != c["t"]:
            ok, msg = False, "|S| != t"
        print("  %s HJ(%d,%d) >= %d  (previous best %d)  %s"
              % ("PASS" if ok else "FAIL", c["t"], r, c["claimed"], c["previous_best"], "" if ok else msg))
        allok &= ok
    print("VERDICT: %s" % ("PASS" if allok else "FAIL"))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
