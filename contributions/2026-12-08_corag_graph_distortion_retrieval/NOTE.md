# Co-RAG: Cognitive-Distortion-Aware Retrieval-Augmented Generation for Emotional Support (`arXiv:2612.11526`)

- **Cycle:** `#2038` | **Contrib:** `#18549` | **Sweep:** `#20045`
- **Opportunity ID:** `OPP-2026-12-08-20075`
- **Domain:** `Graph Retrieval-Augmented Generation (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_corag_graph_distortion_retrieval.py`](./verify_corag_graph_distortion_retrieval.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=ea54e038a89e0394fd089977d52875ccb8f7f77c37f10251869a002aa62e97b3`
- **Lean 4.36.0 Module:** [`lean/CoragGraphDistortionRetrieval.lean`](./lean/CoragGraphDistortionRetrieval.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies non-empty cognitive path index filtering B = {b_{n,i} | P_{n,i} != empty}, Pythagorean unit cosine bounds in [-1, 1], and scale-invariant argmax.

- Verified 7 exact-Q path filtering invariants and S^2 Pythagorean unit cosine retrieval rankings
- Formalized 20 Init-only Lean 4.36.0 theorems including cosSlackUp_nonneg, cosSlackDown_nonneg, and scaled_score_order_preserved (ALL_ZERO_BAD)
