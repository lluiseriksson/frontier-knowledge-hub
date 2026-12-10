# CROSSBOW: Efficient Cross-gated 4D Representation Refinement Built On Frozen Weights for High-Resolution Reconstruction (`arXiv:2612.15486`)

- **Cycle:** `#3361` | **Contrib:** `#25946` | **Sweep:** `#28932`
- **Opportunity ID:** `OPP-2026-12-10-28837`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_crossbow_cross_gated_4d.py`](./verify_crossbow_cross_gated_4d.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bf27964a03888319667187c3a975597681e2d2427263af93f7ced45ce9f7534b`
- **Lean 4.36.0 Module:** [`CrossbowCrossGated4d.lean`](./CrossbowCrossGated4d.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies zero-init cross-gating frozen-weight preservation & gated residual norm scaling ||z' - z||^2 = g^2 ||CA||^2, multi-scale 3*1024 = 3072 token projection with stride^2 ratio conservation, and 5/48 low-rank adapter savings.

- Verified 3 exact-Q 4D reconstruction adapter suites confirming exact zero-gate identity, spatial stride scaling, and low-rank projection savings
- Formalized 20 Init-only Lean 4.36.0 theorems including zero_gate_preserves_frozen, residual_norm_scaling, and gate_magnitude_bounded (ALL_ZERO_BAD)
