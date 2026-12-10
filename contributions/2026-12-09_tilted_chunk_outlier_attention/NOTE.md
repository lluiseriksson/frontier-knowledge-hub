# Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention (`arXiv:2612.09983`)

- **Cycle:** `#2741` | **Contrib:** `#22761` | **Sweep:** `#25197`
- **Opportunity ID:** `OPP-2026-12-09-25102`
- **Domain:** `Machine Learning & Attention Algorithms, Tilted Chunk Summaries (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_tilted_chunk_attention.py`](./verify_tilted_chunk_attention.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac5f7357d7f097ac3cd8acb860d4d353029dd19d1c882b63f3f4c6b2aad2bf2b`
- **Lean 4.36.0 Module:** [`lean/TiltedChunkOutlierAttention.lean`](./lean/TiltedChunkOutlierAttention.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies hybrid L1 normalization error <= 2*sum |Z_C - Zhat_C|/Z, convex shift invariance (13/16), and monotone chunk priority scores.

- Verified 3 exact-Q suites covering hybrid outlier/chunk L1 error bounds (47/885 <= 1/10), shift-equivariant attention (13/16), and priority scores
- Formalized 20 Init-only Lean 4.36.0 theorems including absInt_triangle, convexNum2_bound_upper, and priorityScore_monotone_u (ALL_ZERO_BAD)
