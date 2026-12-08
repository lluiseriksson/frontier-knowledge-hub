# Sweep #20656 — Just Point Transformers (`arXiv:2612.11389`, Cycle #2204)

- **Date:** 2026-12-08
- **Paper:** *Just Point Transformers*, `arXiv:2612.11389` (`Point Cloud Transformers & Linearized Attention Complexity (cs.CV, cs.GR)`)
- **Contribution:** [#18870 — `contributions/2026-12-08_point_transformer_cross_attn_bridge/NOTE.md`](../contributions/2026-12-08_point_transformer_cross_attn_bridge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20686` | **Verifier SHA-256:** `bc6bd703addb4d22d415ef5494418004cefb31df6f3f4e8e4ed687048158a9e8`
- **Verification:** **CLEAN PASS** — `python -W error verify_point_transformer_cross_attn_bridge.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PointTransformerCrossAttnBridge.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q point-cloud resolution scales confirming strict bridge-vs-quadratic attention FLOP savings
- Formalized 20 Init-only Lean 4.36.0 theorems including bridgeCost_le_quad, bridgeCost_le_linearBound, and costSaving_nonneg (ALL_ZERO_BAD)
