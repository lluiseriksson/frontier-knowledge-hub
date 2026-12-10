# Sparse Oriented Spanners in Metric Spaces (`arXiv:2612.09975`)

- **Cycle:** `#2746` | **Contrib:** `#22766` | **Sweep:** `#25202`
- **Opportunity ID:** `OPP-2026-12-09-25107`
- **Domain:** `Computational Geometry, Sparse Metric Oriented Spanners (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_sparse_oriented_spanners.py`](./verify_sparse_oriented_spanners.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9747577ffb494ec054e51d181b0079ea3292e282777c4b6e9f59375ec830b119`
- **Lean 4.36.0 Module:** [`lean/SparseOrientedSpanners.lean`](./lean/SparseOrientedSpanners.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies WSPD oriented dilation threshold s >= (10t+6eps)/eps ([26, 86, 81]), triangle perimeter factor 1+4/s, and odil >= 1 lower bounds.

- Verified 3 exact-Q suites covering WSPD separation cutoffs [26, 86, 81], triangle perimeter bounds (s=8,16,24), and cycle dilation ratios >= 1
- Formalized 20 Init-only Lean 4.36.0 theorems including spanner_eps_threshold, spannerCycleCleared_eq_target, and wspd_cleared_perim_identity (ALL_ZERO_BAD)
