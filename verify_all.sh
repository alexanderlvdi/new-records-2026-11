#!/bin/sh
# Run every checker.  Needs python3 (3.8+); gcc is optional (one extra cross-check).

cd "$(dirname "$0")"
fail=0
for d in erdos-gyarfas-f6 hales-jewett schur-s8 matmul-3x12x16 tcount-gf2-5 hgp-titan23 f11-reducible-d2; do
  echo "=== $d"
  if sh "$d/verify.sh"; then echo "--- $d: PASS"; else echo "--- $d: FAIL"; fail=1; fi
done
[ $fail = 0 ] && echo "ALL PASS" || echo "SOMETHING FAILED"
exit $fail
