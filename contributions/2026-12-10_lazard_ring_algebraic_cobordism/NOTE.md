# Comparison of Lazard ring and diagonal of algebraic cobordism (`arXiv:2612.15456`)

- **Cycle:** `#3389` | **Contrib:** `#26759` | **Sweep:** `#29850`
- **Opportunity ID:** `OPP-2026-12-10-29755`
- **Domain:** `K-Theory and Homology (math.KT); Algebraic Geometry (math.AG); Algebraic Topology (math.AT)`
- **Python Verifier (`-W error`):** [`verify_lazard_ring_algebraic_cobordism.py`](./verify_lazard_ring_algebraic_cobordism.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4fd4523fc2aa00318d871f1d1d8f1aeb8a978eb34ee0c6208bfda17cec291561`
- **Lean 4.36.0 Module:** [`LazardRingAlgebraicCobordism.lean`](./LazardRingAlgebraicCobordism.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lazard polynomial ring partition ranks [1,1,2,3,5,7,11] matching MGL diagonal, exact Gysin excess-intersection expansion (x - v)^c (eq [10]), and MGL slice vanishing thresholds q > a - b + 2d & pushforward -j < 0 (eq:MGLconvergence, thm:CF).

- Verified 3 exact motivic-homotopy suites confirming Lazard partition dimensions, Gysin alternating binomial identities, and MGL slice convergence bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including gysin_degree_one_expand, mgl_convergence_threshold, and projective_pushforward_neg_dim (ALL_ZERO_BAD)
