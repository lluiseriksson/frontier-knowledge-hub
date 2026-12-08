# Sweep #20557 — A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs (`arXiv:2612.11518`, Cycle #2105)

- **Date:** 2026-12-08
- **Paper:** *A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs*, `arXiv:2612.11518` (`Neural Computation Graph Scaling & Merge Calculus (cs.LG)`)
- **Contribution:** [#18771 — `contributions/2026-12-08_merge_calculus_overlap_laws/NOTE.md`](../contributions/2026-12-08_merge_calculus_overlap_laws/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20587` | **Verifier SHA-256:** `268d20f686b8c16720b5adae7583a7a5e16e2f8b43ddd9c3c1b51fcd696d77dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_merge_calculus_overlap_laws.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MergeCalculusOverlapLaws.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q convex parent weight merges, uniform local law invariance, and concatenated DAG path product weights
- Formalized 20 Init-only Lean 4.36.0 theorems including convexNum_lower, stepRec_uniform, and pathWt_mul_concat (ALL_ZERO_BAD)
