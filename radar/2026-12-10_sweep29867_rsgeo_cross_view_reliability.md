# Sweep #29867 — Sketch First, Details Later: Reliability-Guided Self-Supervised Cross-View Geo-Localization (`arXiv:2612.15437`, Cycle #3406)

- **Date:** 2026-12-10
- **Paper:** *Sketch First, Details Later: Reliability-Guided Self-Supervised Cross-View Geo-Localization*, `arXiv:2612.15437` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#26776 — `contributions/2026-12-10_rsgeo_cross_view_reliability/NOTE.md`](../contributions/2026-12-10_rsgeo_cross_view_reliability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29772` | **Verifier SHA-256:** `b9514b99d07831b86dac1c4a6361e03b8a9f0e4923efd96b662365ae1ba3d00d`
- **Verification:** **CLEAN PASS** — `python -W error verify_rsgeo_cross_view_reliability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RsgeoCrossViewReliability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cross-view geo-localization suites confirming [0,1] reliability mask bounds, L_1 SRG loss & min-max scaling, and multi-stage InfoNCE margins
- Formalized 20 Init-only Lean 4.36.0 theorems including structural_reliability_nonneg, structural_reliability_le_one, and stage1_coupled_loss_nonneg (ALL_ZERO_BAD)
