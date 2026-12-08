# Dense Multiple Values with a Directionally Full Branch Germ in Peano Fillings (`arXiv:2612.11519`)

Pure-stdlib discrete Peano curve traversal verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of frontier multiple values and branch ranks (arXiv:2612.11519):

- Exact construction of $3^k \times 3^k$ Peano lattice traversals ($k=1,2,3$), verifying unit-step continuity, subinterval frontier boundaries, and interior seam multiplicities.
- Point–Cross rank-$n$ spanning bounds and compactness window cover counts.

## Files
- `verify_peano_fillings_multiple_values.py` — pure-stdlib exact Peano lattice & seam verifier.
- `lean/PeanoFillingsMultipleValues.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
