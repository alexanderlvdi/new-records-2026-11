# Balanced hypergraph partitions on titan23 circuits

Four partitions that cut fewer nets than the best entries on the UCSD / ABKGroup hypergraph partitioning
leaderboard (https://vlsicad.ucsd.edu/partitioning/), for the same circuit, number of blocks k and balance
tolerance eps (2 percentage points).

| circuit | k | eps | cut found | previous best (leaderboard, tolerance up to 2) |
|---|---|---|---|---|
| LU230 | 3 | 2 | 4616 | 4648 (TritonPart, eps 2 entry) |
| SLAM_spheric | 3 | 2 | 2634 | 2677 (K-SpecPart, eps 2 entry) |
| sparcT1_core | 4 | 2 | 2168 | 2174 (FastPart No KEP, eps 2 entry) |
| LU230 | 4 | 1 | 5304 | 5405 (FastPart No KEP, eps 1 entry) |

The LU230 k=4 partition at eps 1 was read against the leaderboard on 24 Nov 2026 (eps 1: 5405, eps 2: 5538).
The entries with looser tolerance (5, 10, 20: 5233, 5125, 4806) were scored at eps 1 and all break the balance
bounds, so none of them is a legal competitor. Its file is `LU230_k4_eps1_cut5304.part`, found with the same method.

The leaderboard page was read on 29 Nov 2026. Its data was byte-identical (sha256 80427024...) to the copies
read on 24 Nov 2026 and 28 Nov 2026. Entries with a looser tolerance (5, 10, 20) were downloaded and scored at
eps 2; none of them is legal there, so none beats the numbers above.

## Method

Each partition comes from a seeded Mt-KaHyPar quality run (V-cycle refinement) started from the best posted
partition of that cell. The leaderboard's tolerance is in percentage points around 100/k percent, which differs
from the relative tolerance Mt-KaHyPar uses, so the refinement was run with the converted value and the result
checked against the percentage-point rule.

## What is checked

`sh verify.sh` runs `check_hgp.py` on each partition. It reads the hMetis graph (stored as `.hgr.gz`), requires
one block id in 0..k-1 per vertex, checks that every block weight lies within 100/k plus or minus eps percent of
the total weight (exact fractions, both bounds), and counts the hyperedges that touch more than one block. It
accepts only if the cut equals the number in the file name. The checker also merges two blocks as a control that
must be rejected, and `verify.sh` feeds a damaged copy of each partition that must be rejected.

The graph files are the ones used in the search; their sha256 are

    LU230.hgr           44ce3c88235357f1b3fc7fcf6a4583954bc76c9b1a196502ab4166ec537822d0
    SLAM_spheric.hgr    292c67eb8135714aa4a5ff25101f45b787f6a69babaebef2b21a5e7d010fe912
    sparcT1_core.hgr    ab05577c20834e52a5a73b4c17f1035ec9ea94c84b0b96085f37eda6dc0dcb4d

The partitions also passed the leaderboard's own evaluator code (the ABKGroup golden evaluator, with the
min-and-max balance fix) in an earlier check. That code is not part of this folder.

## What is not checked

The graph files were not re-downloaded from the original benchmark source; they are pinned by hash and by
reproducing the posted partitions' own cuts. The partitions are not submitted to the leaderboard, so the
leaderboard has not accepted them. The gaps are small (0.7%, 1.6% and 0.3%). Other balance conventions would
change what counts as legal.
