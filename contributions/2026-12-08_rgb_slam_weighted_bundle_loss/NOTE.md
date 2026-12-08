# RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations (`arXiv:2612.11255`)

- **Cycle:** `#2218` | **Contrib:** `#18884` | **Sweep:** `#20670`
- **Opportunity ID:** `OPP-2026-12-08-20700`
- **Domain:** `RGB SLAM Gaussian Splatting & Bundle Adjustment (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_rgb_slam_weighted_bundle_loss.py`](./verify_rgb_slam_weighted_bundle_loss.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e7e6bdfcef51ef79ce7ce39f53adc9033458733aa5263846c52d97fcf2a49d54`
- **Lean 4.36.0 Module:** [`lean/RgbSlamWeightedBundleLoss.lean`](./lean/RgbSlamWeightedBundleLoss.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies composite SLAM mapping loss dominance, flow noise residual identity ||a - a_bar||^2 = ||delta||^2, and pinhole radius scaling invariance.

- Verified 3 exact-Q SLAM mapping frames confirming non-negative weighted loss components and flow noise variance preservation
- Formalized 20 Init-only Lean 4.36.0 theorems including mapLoss_ge_visual, flowErrSq_exact, and scaleRadiusDiff_scale_inv (ALL_ZERO_BAD)
