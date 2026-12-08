# Genus Two Surface Subgroups in PSL(n, R) (`arXiv:2612.11594`)

Pure-stdlib exact integer/rational matrix verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Hitchin/Anosov surface subgroup constructions in `PSL(n, R)` (arXiv:2612.11594):

- Exact matrix verification of the conjugation `M_k = A_k J` over `Z`, involution `J^2 = I`, symmetry `M_k^T = M_k`, and `det(A_k) = 1`.
- Exact signature counts `(k, n - k)` for Anosov representations across `SL(2, R)`-embeddings and genus-two amalgamation degrees `4 <= deg(p) <= 2(n-1)` vs maximal `n(n-1)/2`.

## Files
- `verify_genus_two_surface_subgroups_psln.py` — pure-stdlib zero-float matrix & signature verifier.
- `lean/GenusTwoSurfaceSubgroupsPsln.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
