# <3,12,16> matrix multiplication with 431 products over the integers

**Statement.** `scheme_Z_3x12x16_r431.txt` is a bilinear algorithm that multiplies a 3x12 matrix by a 12x16 matrix
with 431 scalar multiplications. All coefficients are in {-1, 0, 1}, so it works over any ring.

**Previous best.** The FastMatrixMultiplication catalogue (github.com/dronperminov/FastMatrixMultiplication,
`docs/ranks.md`, read 28 Nov 2026) lists 3x12x16 as 432 for both the ternary (ZT) and integer (Z) columns, and 428
in the rational (Q) column. So this improves the integer and ternary entries by one product. It does **not**
beat the best known rank for the shape overall, since 428 over Q is lower.

**How it was made.** The scheme is a split of the product into two smaller blocks (108 + 323 products) using
existing catalogue schemes, so it is a closure-type improvement and not a new method. I found no further cells in
the catalogue that it improves.

**File format.** First line is the rank r = 431. Each following line is one product: 36 numbers for the matrix
a (3x12, row-major), 192 for b (12x16, row-major), 48 for c (3x16, row-major, not transposed). The identity checked
is: sum over products of a[i,j] * b[j2,k] * c[i2,k2] equals 1 when i = i2, j = j2, k = k2, and 0 otherwise. Other
tools may store c transposed.

**Verify.** `sh verify.sh` (under a second). `check_scheme.py` uses only the standard library, expands every
product exactly into integers and compares all 331776 tensor entries. It also runs a copy with one coefficient
changed, which must fail.
