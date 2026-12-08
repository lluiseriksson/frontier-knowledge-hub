# Sweep #20655 — MVC-EM: Adapting Semantic Segmentation for Multi-View Consistency via LiDAR Geometry and Cross-View Self-Training (`arXiv:2612.11273`, Cycle #2203)

- **Date:** 2026-12-08
- **Paper:** *MVC-EM: Adapting Semantic Segmentation for Multi-View Consistency via LiDAR Geometry and Cross-View Self-Training*, `arXiv:2612.11273` (`Multi-View Semantic Segmentation & LiDAR Consensus (cs.CV)`)
- **Contribution:** [#18869 — `contributions/2026-12-08_multiview_semantic_consistency_bounds/NOTE.md`](../contributions/2026-12-08_multiview_semantic_consistency_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20685` | **Verifier SHA-256:** `f604921962bdb6c47771a6f4159b4db230c9993ef368754b94660e23ababd84d`
- **Verification:** **CLEAN PASS** — `python -W error verify_multiview_semantic_consistency_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultiviewSemanticConsistencyBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-view segmentation vote distributions confirming 1/C <= q <= 1 plurality consensus and flip rate normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including stable_plus_flips, unanimous_classes_excess, and stableCnt_shift (ALL_ZERO_BAD)
