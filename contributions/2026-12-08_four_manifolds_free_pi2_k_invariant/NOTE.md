# Smooth 4-Manifolds with Free pi_2 and the k-Invariant (`arXiv:2612.11584`)

- **Cycle:** `#1773` | **Contrib:** `#17944` | **Sweep:** `#19335`
- **Opportunity ID:** `OPP-2026-12-08-19365`
- **Domain:** `Geometric & Algebraic Topology (math.GT, math.AT)`
- **Python Verifier (`-W error`):** [`verify_four_manifolds_free_pi2_k_invariant.py`](./verify_four_manifolds_free_pi2_k_invariant.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=63d7472c6a3ba3598dee45ba056ca6e9e1dbb88fdc3db68e22c79a5c9717cd1e`
- **Lean 4.36.0 Module:** [`lean/FourManifoldsFreePi2KInvariant.lean`](./lean/FourManifoldsFreePi2KInvariant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Classifies quadratic 2-types and k-invariants of smooth 4-manifolds with free pi_2, separating trivial S^1 x S^2 families (q_Q = (0)) from order-2 RP^3 # (RP^3 x S^1) (q_Q = (2)).

- Verified exact Z/2Z and Z/4Z quadratic form evaluations, Euler characteristic connected-sum formulas, and order-2 k-invariant obstructions
- Formalized 20 Init-only Lean 4.36.0 theorems for quadratic type parity laws, connected-sum additivity, and free pi_2 rank bounds (ALL_ZERO_BAD)
