# Sweep #28933 — DiFF3R: Distractor-Free Feed-Forward 3D Reconstruction via Cross-View Feature Completion (`arXiv:2612.15485`, Cycle #3362)

- **Date:** 2026-12-10
- **Paper:** *DiFF3R: Distractor-Free Feed-Forward 3D Reconstruction via Cross-View Feature Completion*, `arXiv:2612.15485` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#25947 — `contributions/2026-12-10_diff3r_cross_view_flow/NOTE.md`](../contributions/2026-12-10_diff3r_cross_view_flow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28838` | **Verifier SHA-256:** `bb3a059d5ec8670c526ac580fb5562bbc877a3978ec5ad7ab2fc4a6d46d78666`
- **Verification:** **CLEAN PASS** — `python -W error verify_diff3r_cross_view_flow.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Diff3rCrossViewFlow.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cross-view flow-matching suites confirming rectified velocity endpoint recovery, rational stopping score, and clean-distractor margin
- Formalized 20 Init-only Lean 4.36.0 theorems including flow_euler_exact_recovery, flow_velocity_endpoint_diff, and adaptive_ratio_threshold_pass (ALL_ZERO_BAD)
