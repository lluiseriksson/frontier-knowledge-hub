# SplatStamp: Multi-View Visible Watermarking for Feed-Forward 3D Gaussian Splatting (`arXiv:2612.08949`)

- **Cycle:** `#3137` | **Contrib:** `#25027` | **Sweep:** `#27818`
- **Opportunity ID:** `OPP-2026-12-10-27723`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_splat_stamp_watermark.py`](./verify_splat_stamp_watermark.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c7cc80eb228bf1a2493bd46579fded4f56baffde0cd7de69ab36765dc7f57e93`
- **Lean 4.36.0 Module:** [`SplatStampWatermark.lean`](./SplatStampWatermark.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies alpha-composited watermark target bounds eq:stamp_target, orthogonal expanded-box local ring partition A_k * B_k = 0 eq:stamp_local_mask, and clipped l_inf perturbation box eq:stamp_budget.

- Verified 3 exact-Q multi-view compositing suites confirming convex range invariance in [0, 1], disjoint watermark-vs-ring mask orthogonality, and box-clipped l_inf stability
- Formalized 20 Init-only Lean 4.36.0 theorems including alpha_composite_upper_unit, mask_ring_disjoint_zero, and clip_preserves_linf_upper (ALL_ZERO_BAD)
