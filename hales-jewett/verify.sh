#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 check_hj.py certificates.json
# damaged copy: change one residue of the (19,2) certificate; the checker must reject it
tmp="$(mktemp)"
sed 's/5942870/5942871/' certificates.json > "$tmp"
if python3 check_hj.py "$tmp" > /dev/null; then
  rm -f "$tmp"
  echo "damaged copy was accepted"
  exit 1
fi
rm -f "$tmp"
echo "damaged copy rejected, as it should be"
