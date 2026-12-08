# Sweep #20670 — RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations (`arXiv:2612.11255`, Cycle #2218)

- **Date:** 2026-12-08
- **Paper:** *RGB SLAM with Deep Flow Priors and Per-Pixel Planar Gaussian Representations*, `arXiv:2612.11255` (`RGB SLAM Gaussian Splatting & Bundle Adjustment (cs.CV)`)
- **Contribution:** [#18884 — `contributions/2026-12-08_rgb_slam_weighted_bundle_loss/NOTE.md`](../contributions/2026-12-08_rgb_slam_weighted_bundle_loss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20700` | **Verifier SHA-256:** `e7e6bdfcef51ef79ce7ce39f53adc9033458733aa5263846c52d97fcf2a49d54`
- **Verification:** **CLEAN PASS** — `python -W error verify_rgb_slam_weighted_bundle_loss.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RgbSlamWeightedBundleLoss.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SLAM mapping frames confirming non-negative weighted loss components and flow noise variance preservation
- Formalized 20 Init-only Lean 4.36.0 theorems including mapLoss_ge_visual, flowErrSq_exact, and scaleRadiusDiff_scale_inv (ALL_ZERO_BAD)
