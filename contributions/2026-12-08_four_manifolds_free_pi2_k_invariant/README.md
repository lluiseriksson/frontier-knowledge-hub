# Smooth 4-Manifolds with Free pi_2 and the k-Invariant (`arXiv:2612.11584`)

Pure-stdlib exact cohomology/quadratic-type verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of smooth 4-manifolds with free `pi_2` and vanishing `k`-invariant (arXiv:2612.11584):

- Exact algebraic verification of Corollary `cor:s1s2` (`q_Q = (0)`, trivial `k`-invariant) and Corollary `cor:rp3` (`q_Q = (2)`, order-2 `k`-invariant on `RP^3 # (RP^3 x S^1)`).
- Exact quadratic form parity laws (`Z/2Z` vs `Z/4Z`), Euler characteristic additivity under connected sum, and rank-nullity identities for `pi_2`.

## Files
- `verify_four_manifolds_free_pi2_k_invariant.py` — pure-stdlib zero-float algebraic invariant verifier.
- `lean/FourManifoldsFreePi2KInvariant.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
