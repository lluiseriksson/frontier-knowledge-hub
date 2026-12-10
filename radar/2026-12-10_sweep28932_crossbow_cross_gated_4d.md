# Sweep #28932 — CROSSBOW: Efficient Cross-gated 4D Representation Refinement Built On Frozen Weights for High-Resolution Reconstruction (`arXiv:2612.15486`, Cycle #3361)

- **Date:** 2026-12-10
- **Paper:** *CROSSBOW: Efficient Cross-gated 4D Representation Refinement Built On Frozen Weights for High-Resolution Reconstruction*, `arXiv:2612.15486` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#25946 — `contributions/2026-12-10_crossbow_cross_gated_4d/NOTE.md`](../contributions/2026-12-10_crossbow_cross_gated_4d/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28837` | **Verifier SHA-256:** `bf27964a03888319667187c3a975597681e2d2427263af93f7ced45ce9f7534b`
- **Verification:** **CLEAN PASS** — `python -W error verify_crossbow_cross_gated_4d.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CrossbowCrossGated4d.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 4D reconstruction adapter suites confirming exact zero-gate identity, spatial stride scaling, and low-rank projection savings
- Formalized 20 Init-only Lean 4.36.0 theorems including zero_gate_preserves_frozen, residual_norm_scaling, and gate_magnitude_bounded (ALL_ZERO_BAD)
