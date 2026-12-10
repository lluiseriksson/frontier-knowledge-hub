# Sketch First, Details Later: Reliability-Guided Self-Supervised Cross-View Geo-Localization (`arXiv:2612.15437`)

- **Cycle:** `#3406` | **Contrib:** `#26776` | **Sweep:** `#29867`
- **Opportunity ID:** `OPP-2026-12-10-29772`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_rsgeo_cross_view_reliability.py`](./verify_rsgeo_cross_view_reliability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b9514b99d07831b86dac1c4a6361e03b8a9f0e4923efd96b662365ae1ba3d00d`
- **Lean 4.36.0 Module:** [`RsgeoCrossViewReliability.lean`](./RsgeoCrossViewReliability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies RSGeo structural reliability weight M_i^R = (1/2)*(1 + min <F_a, F_b>) in [0, 1] and monotonicity under artifact filtering, L_1 distillation L_SRG & min-max discriminative score M_i^D in [0, 1], and coupled InfoNCE positive margin s_{ii} > s_{ij}.

- Verified 3 exact-Q cross-view geo-localization suites confirming [0,1] reliability mask bounds, L_1 SRG loss & min-max scaling, and multi-stage InfoNCE margins
- Formalized 20 Init-only Lean 4.36.0 theorems including structural_reliability_nonneg, structural_reliability_le_one, and stage1_coupled_loss_nonneg (ALL_ZERO_BAD)
