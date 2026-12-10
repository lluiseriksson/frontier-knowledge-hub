# DiFF3R: Distractor-Free Feed-Forward 3D Reconstruction via Cross-View Feature Completion (`arXiv:2612.15485`)

- **Cycle:** `#3362` | **Contrib:** `#25947` | **Sweep:** `#28933`
- **Opportunity ID:** `OPP-2026-12-10-28838`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_diff3r_cross_view_flow.py`](./verify_diff3r_cross_view_flow.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bb3a059d5ec8670c526ac580fb5562bbc877a3978ec5ad7ab2fc4a6d46d78666`
- **Lean 4.36.0 Module:** [`Diff3rCrossViewFlow.lean`](./Diff3rCrossViewFlow.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rectified flow-matching Euler single-step recovery z(t) + (1-t)*v* = z_clean identically across all t, adaptive token stopping score ratio r^2 = 1/150 < 1/100, and attention simplex conservation.

- Verified 3 exact-Q cross-view flow-matching suites confirming rectified velocity endpoint recovery, rational stopping score, and clean-distractor margin
- Formalized 20 Init-only Lean 4.36.0 theorems including flow_euler_exact_recovery, flow_velocity_endpoint_diff, and adaptive_ratio_threshold_pass (ALL_ZERO_BAD)
