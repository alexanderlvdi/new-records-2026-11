#!/bin/sh
# Check the rank-431 scheme for <3,12,16>, plus a control that must fail.
set -e
cd "$(dirname "$0")"
echo "scheme:"
python3 check_scheme.py scheme_Z_3x12x16_r431.txt 3 12 16
echo "control (one coefficient changed, must FAIL):"
python3 - <<'PY'
toks = open("scheme_Z_3x12x16_r431.txt").read().split()
i = next(k for k in range(1, len(toks)) if toks[k] == "0")
toks[i] = "1"
L = 276
open("/tmp/_scheme_bad.txt", "w").write(toks[0] + "\n" + "\n".join(" ".join(toks[1 + t * L:1 + (t + 1) * L]) for t in range(431)) + "\n")
PY
if python3 check_scheme.py /tmp/_scheme_bad.txt 3 12 16; then echo "control did not fail"; exit 1; fi
rm -f /tmp/_scheme_bad.txt
