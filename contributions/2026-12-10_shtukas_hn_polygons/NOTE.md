# On compactifications of stacks of shtukas (`arXiv:2612.09544`)

- **Cycle:** `#2912` | **Contrib:** `#23677` | **Sweep:** `#26258`
- **Opportunity ID:** `OPP-2026-12-10-26163`
- **Domain:** `Algebraic Geometry & Stacks of Shtukas (math.AG)`
- **Python Verifier (`-W error`):** [`verify_shtukas_hn_polygon.py`](./verify_shtukas_hn_polygon.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c30a6f3a5013463ff86e4c0bbaff5d4ec1f2b191b94fe04a37ec34f5aefe3345`
- **Lean 4.36.0 Module:** [`ShtukasHNPolygons.lean`](./ShtukasHNPolygons.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational Harder-Narasimhan convex polygons def: HN polygon, coweight dominance partial order lambda <= mu, normalized degree zero-sum laws ndeg F + ndeg(E/F) = 0, and Hecke/shtuka relative smoothness dimensions.

- Verified 3 exact-Q suites covering HN concave slope sequences, coweight dominance chains in (Z^4)_+, normalized degree additivity, and smoothness dimensions
- Formalized 20 Init-only Lean 4.36.0 theorems including hn_concavity_two_p, normalized_degree_zero_sum, and subbundle_stabilizing_neg_iff (ALL_ZERO_BAD)
