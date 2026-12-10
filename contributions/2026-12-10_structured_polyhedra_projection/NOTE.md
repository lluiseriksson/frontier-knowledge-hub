# Efficient Projection onto the Intersection of Structured Polyhedra and a Hyperplane (`arXiv:2612.08427`)

- **Cycle:** `#3318` | **Contrib:** `#25903` | **Sweep:** `#28889`
- **Opportunity ID:** `OPP-2026-12-10-28794`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_structured_polyhedra_projection.py`](./verify_structured_polyhedra_projection.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6a47b5462dabce027b2723e219886d35c8339b0fef25609750585a0d1de8fa30`
- **Lean 4.36.0 Module:** [`StructuredPolyhedraProjection.lean`](./StructuredPolyhedraProjection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies piecewise-affine dual hyperplane residual phi(theta) exact root theta* = 4/5 with isotonic-box KKT solution [4, 7/5, 1/5, 0] (f_eq_gen), 4-step bisection contraction [3/4, 7/8] of width 1/8 (thm:root-finding-rates), and Hoffman polyhedral error dist^2 = 1/16 (lem:hoffman).

- Verified 3 exact-Q convex-projection suites confirming dual root theta*=4/5, monotone bracket halving [3/4, 7/8], and Hoffman error gap 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including bracket_monotone_shrink, bisection_root_inside, and isotonic_chain_step (ALL_ZERO_BAD)
