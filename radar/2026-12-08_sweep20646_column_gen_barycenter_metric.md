# Sweep #20646 — A supervised learning filter for column selection in column generation-and-enumeration algorithm (`arXiv:2612.11297`, Cycle #2194)

- **Date:** 2026-12-08
- **Paper:** *A supervised learning filter for column selection in column generation-and-enumeration algorithm*, `arXiv:2612.11297` (`Column Generation Filtering & Barycentric Features (cs.LG, math.OC)`)
- **Contribution:** [#18860 — `contributions/2026-12-08_column_gen_barycenter_metric/NOTE.md`](../contributions/2026-12-08_column_gen_barycenter_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20676` | **Verifier SHA-256:** `aa8fe7a6b652303264ef2d8811145d2ee13764ca9145c44524ad79e2b95bffe8`
- **Verification:** **CLEAN PASS** — `python -W error verify_column_gen_barycenter_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ColumnGenBarycenterMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q weighted column centers of mass confirming exact parallel-axis decomposition and inertia optimality
- Formalized 20 Init-only Lean 4.36.0 theorems including dist2Sq_shift, paraAxis1_equal_ref, and dist2Sq_symm (ALL_ZERO_BAD)
