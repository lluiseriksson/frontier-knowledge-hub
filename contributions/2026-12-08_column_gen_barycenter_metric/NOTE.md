# A supervised learning filter for column selection in column generation-and-enumeration algorithm (`arXiv:2612.11297`)

- **Cycle:** `#2194` | **Contrib:** `#18860` | **Sweep:** `#20646`
- **Opportunity ID:** `OPP-2026-12-08-20676`
- **Domain:** `Column Generation Filtering & Barycentric Features (cs.LG, math.OC)`
- **Python Verifier (`-W error`):** [`verify_column_gen_barycenter_metric.py`](./verify_column_gen_barycenter_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aa8fe7a6b652303264ef2d8811145d2ee13764ca9145c44524ad79e2b95bffe8`
- **Lean 4.36.0 Module:** [`lean/ColumnGenBarycenterMetric.lean`](./lean/ColumnGenBarycenterMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies LP/IP barycenter Euclidean feature distances, parallel-axis inertia optimality, and global translation invariance.

- Verified 3 exact-Q weighted column centers of mass confirming exact parallel-axis decomposition and inertia optimality
- Formalized 20 Init-only Lean 4.36.0 theorems including dist2Sq_shift, paraAxis1_equal_ref, and dist2Sq_symm (ALL_ZERO_BAD)
