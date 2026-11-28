#!/bin/sh
# 47-row matrix must have the same tensor as the 98-row GF(2^5) matrix; a damaged copy must not.
set -e
cd "$(dirname "$0")"
python3 check_tcount.py P0_gf25_98x15.txt tcount47_gf25_47x15.txt 47
echo "control (one bit flipped, must FAIL):"
python3 - <<'PY'
rows = open("tcount47_gf25_47x15.txt").read().split()
r = list(rows[0]); r[3] = "1" if r[3] == "0" else "0"; rows[0] = "".join(r)
open("/tmp/_tc_bad.txt", "w").write("\n".join(rows) + "\n")
PY
if python3 check_tcount.py P0_gf25_98x15.txt /tmp/_tc_bad.txt 47; then echo "control did not fail"; exit 1; fi
rm -f /tmp/_tc_bad.txt
