# Sweep #21159 — FuseBack: Fusion-to-Encoder Feedback for RGB-IR Object Detection (`arXiv:2612.11157`, Cycle #2262)

- **Date:** 2026-12-08
- **Paper:** *FuseBack: Fusion-to-Encoder Feedback for RGB-IR Object Detection*, `arXiv:2612.11157` (`RGB-IR Multimodal Fusion & Convex Residual Gating (cs.CV)`)
- **Contribution:** [#19198 — `contributions/2026-12-08_fuseback_convex_gate_blend/NOTE.md`](../contributions/2026-12-08_fuseback_convex_gate_blend/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21189` | **Verifier SHA-256:** `09e57ba2083a894ec5a94123a1d637a25d5a2c4fa7bf50e98a951e4681fac642`
- **Verification:** **CLEAN PASS** — `python -W error verify_fuseback_convex_gate_blend.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FusebackConvexGateBlend.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q RGB-IR gated fusion regimes confirming convex interpolation bounds and dual-channel conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including gateBlend_complement_sum, gateBlend_ge_min, and gateBlend_le_max (ALL_ZERO_BAD)
