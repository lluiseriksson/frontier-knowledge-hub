# MVC-EM: Adapting Semantic Segmentation for Multi-View Consistency via LiDAR Geometry and Cross-View Self-Training (`arXiv:2612.11273`)

- **Cycle:** `#2203` | **Contrib:** `#18869` | **Sweep:** `#20655`
- **Opportunity ID:** `OPP-2026-12-08-20685`
- **Domain:** `Multi-View Semantic Segmentation & LiDAR Consensus (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_multiview_semantic_consistency_bounds.py`](./verify_multiview_semantic_consistency_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f604921962bdb6c47771a6f4159b4db230c9993ef368754b94660e23ababd84d`
- **Lean 4.36.0 Module:** [`lean/MultiviewSemanticConsistencyBounds.lean`](./lean/MultiviewSemanticConsistencyBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MVC-EM cross-view flip conservation stable + flips = valid and pigeonhole plurality vote lower bound k * maxCnt >= votes.

- Verified 3 exact-Q multi-view segmentation vote distributions confirming 1/C <= q <= 1 plurality consensus and flip rate normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including stable_plus_flips, unanimous_classes_excess, and stableCnt_shift (ALL_ZERO_BAD)
