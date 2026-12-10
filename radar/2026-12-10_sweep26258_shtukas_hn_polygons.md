# Sweep #26258 — On compactifications of stacks of shtukas (`arXiv:2612.09544`, Cycle #2912)

- **Date:** 2026-12-10
- **Paper:** *On compactifications of stacks of shtukas*, `arXiv:2612.09544` (`Algebraic Geometry & Stacks of Shtukas (math.AG)`)
- **Contribution:** [#23677 — `contributions/2026-12-10_shtukas_hn_polygons/NOTE.md`](../contributions/2026-12-10_shtukas_hn_polygons/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26163` | **Verifier SHA-256:** `c30a6f3a5013463ff86e4c0bbaff5d4ec1f2b191b94fe04a37ec34f5aefe3345`
- **Verification:** **CLEAN PASS** — `python -W error verify_shtukas_hn_polygon.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShtukasHNPolygons.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering HN concave slope sequences, coweight dominance chains in (Z^4)_+, normalized degree additivity, and smoothness dimensions
- Formalized 20 Init-only Lean 4.36.0 theorems including hn_concavity_two_p, normalized_degree_zero_sum, and subbundle_stabilizing_neg_iff (ALL_ZERO_BAD)
