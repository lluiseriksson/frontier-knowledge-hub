# FuseBack: Fusion-to-Encoder Feedback for RGB-IR Object Detection (`arXiv:2612.11157`)

- **Cycle:** `#2262` | **Contrib:** `#19198` | **Sweep:** `#21159`
- **Opportunity ID:** `OPP-2026-12-08-21189`
- **Domain:** `RGB-IR Multimodal Fusion & Convex Residual Gating (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_fuseback_convex_gate_blend.py`](./verify_fuseback_convex_gate_blend.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=09e57ba2083a894ec5a94123a1d637a25d5a2c4fa7bf50e98a951e4681fac642`
- **Lean 4.36.0 Module:** [`lean/FusebackConvexGateBlend.lean`](./lean/FusebackConvexGateBlend.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies FuseBack convex gate blend sandwich S*g <= alpha*f + (S-alpha)*g <= S*f (g <= f), gate complementarity sum, and translation shift.

- Verified 3 exact-Q RGB-IR gated fusion regimes confirming convex interpolation bounds and dual-channel conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including gateBlend_complement_sum, gateBlend_ge_min, and gateBlend_le_max (ALL_ZERO_BAD)
