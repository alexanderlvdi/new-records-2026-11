#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 check_reducible.py 11 2 set_40.txt 40
# damaged copy 1: first weight raised to 999, so a weight inequality breaks
sed '1s/ [-0-9]*$/ 999/' set_40.txt > damaged.tmp
if python3 check_reducible.py 11 2 damaged.tmp 40 > /dev/null; then echo "damaged input accepted: checker is broken"; rm -f damaged.tmp; exit 1; fi
echo "  damaged weights rejected (as it should be)"
# damaged copy 2: last point removed, so the size is 39 and the size demand 40 fails
sed '$d' set_40.txt > damaged.tmp
if python3 check_reducible.py 11 2 damaged.tmp 40 > /dev/null; then echo "short input accepted: checker is broken"; rm -f damaged.tmp; exit 1; fi
echo "  set with a point removed rejected for size (as it should be)"
rm -f damaged.tmp
