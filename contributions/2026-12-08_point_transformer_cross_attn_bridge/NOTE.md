# Just Point Transformers (`arXiv:2612.11389`)

- **Cycle:** `#2204` | **Contrib:** `#18870` | **Sweep:** `#20656`
- **Opportunity ID:** `OPP-2026-12-08-20686`
- **Domain:** `Point Cloud Transformers & Linearized Attention Complexity (cs.CV, cs.GR)`
- **Python Verifier (`-W error`):** [`verify_point_transformer_cross_attn_bridge.py`](./verify_point_transformer_cross_attn_bridge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bc6bd703addb4d22d415ef5494418004cefb31df6f3f4e8e4ed687048158a9e8`
- **Lean 4.36.0 Module:** [`lean/PointTransformerCrossAttnBridge.lean`](./lean/PointTransformerCrossAttnBridge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies anchor cross-attention bridge complexity 2 N_in N_A + L N_A^2 <= N_in^2 under capacity cap (2 + L) N_A <= N_in.

- Verified 3 exact-Q point-cloud resolution scales confirming strict bridge-vs-quadratic attention FLOP savings
- Formalized 20 Init-only Lean 4.36.0 theorems including bridgeCost_le_quad, bridgeCost_le_linearBound, and costSaving_nonneg (ALL_ZERO_BAD)
