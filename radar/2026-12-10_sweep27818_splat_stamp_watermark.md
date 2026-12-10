# Sweep #27818 — SplatStamp: Multi-View Visible Watermarking for Feed-Forward 3D Gaussian Splatting (`arXiv:2612.08949`, Cycle #3137)

- **Date:** 2026-12-10
- **Paper:** *SplatStamp: Multi-View Visible Watermarking for Feed-Forward 3D Gaussian Splatting*, `arXiv:2612.08949` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#25027 — `contributions/2026-12-10_splat_stamp_watermark/NOTE.md`](../contributions/2026-12-10_splat_stamp_watermark/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27723` | **Verifier SHA-256:** `c7cc80eb228bf1a2493bd46579fded4f56baffde0cd7de69ab36765dc7f57e93`
- **Verification:** **CLEAN PASS** — `python -W error verify_splat_stamp_watermark.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SplatStampWatermark.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-view compositing suites confirming convex range invariance in [0, 1], disjoint watermark-vs-ring mask orthogonality, and box-clipped l_inf stability
- Formalized 20 Init-only Lean 4.36.0 theorems including alpha_composite_upper_unit, mask_ring_disjoint_zero, and clip_preserves_linf_upper (ALL_ZERO_BAD)
