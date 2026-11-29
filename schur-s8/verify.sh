#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 check_schur.py partition_5382.txt
# damaged copy (integer 2 moved into the class of 1, so 1 + 1 = 2) has to be rejected
python3 -c "w=list(open('partition_5382.txt').read().strip()); w[1]=w[0]; open('damaged.tmp','w').write(''.join(w))"
if python3 check_schur.py damaged.tmp > /dev/null; then echo "damaged input accepted: checker is broken"; rm -f damaged.tmp; exit 1; fi
echo "  damaged input rejected (as it should be)"
rm -f damaged.tmp
