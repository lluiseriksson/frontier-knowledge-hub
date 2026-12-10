# Sweep #25197 — Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention (`arXiv:2612.09983`, Cycle #2741)

- **Date:** 2026-12-09
- **Paper:** *Averages Hide Needles: Tilted Chunk Summaries with Exact Outliers for Long-Context Attention*, `arXiv:2612.09983` (`Machine Learning & Attention Algorithms, Tilted Chunk Summaries (cs.CL)`)
- **Contribution:** [#22761 — `contributions/2026-12-09_tilted_chunk_outlier_attention/NOTE.md`](../contributions/2026-12-09_tilted_chunk_outlier_attention/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25102` | **Verifier SHA-256:** `ac5f7357d7f097ac3cd8acb860d4d353029dd19d1c882b63f3f4c6b2aad2bf2b`
- **Verification:** **CLEAN PASS** — `python -W error verify_tilted_chunk_attention.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TiltedChunkOutlierAttention.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering hybrid outlier/chunk L1 error bounds (47/885 <= 1/10), shift-equivariant attention (13/16), and priority scores
- Formalized 20 Init-only Lean 4.36.0 theorems including absInt_triangle, convexNum2_bound_upper, and priorityScore_monotone_u (ALL_ZERO_BAD)
