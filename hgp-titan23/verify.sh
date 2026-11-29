#!/bin/sh
set -e
cd "$(dirname "$0")"
run() {  # graph part k eps cut
  echo "$2"
  python3 check_hgp.py "$1" "$2" "$3" "$4" "$5"
  # damaged copy: the first 40000 vertices are all put in block 0, which has to be rejected
  sed '1,40000s/.*/0/' "$2" > damaged.tmp
  if python3 check_hgp.py "$1" damaged.tmp "$3" "$4" "$5" > /dev/null 2>&1; then
    echo "damaged input accepted: checker is broken"; rm -f damaged.tmp; exit 1
  fi
  echo "  damaged input rejected (as it should be)"
  rm -f damaged.tmp
}
run LU230.hgr.gz LU230_k3_eps2_cut4616.part 3 2 4616
run SLAM_spheric.hgr.gz SLAM_spheric_k3_eps2_cut2634.part 3 2 2634
run sparcT1_core.hgr.gz sparcT1_core_k4_eps2_cut2168.part 4 2 2168
run LU230.hgr.gz LU230_k4_eps1_cut5304.part 4 1 5304
