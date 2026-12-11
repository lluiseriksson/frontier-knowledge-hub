# SoPhy: Physically Plausible Video Generation via Self-Distillation (`arXiv:2612.17344`)

- **Cycle:** `#3448` | **Contrib:** `#27203` | **Sweep:** `#30354`
- **Opportunity ID:** `OPP-2026-12-11-30259`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_sophy_self_distillation_video.py`](./verify_sophy_self_distillation_video.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be0b54e7823a7265df1b7bdb6a921f8258ab05770b0f9328237b094af0307510`
- **Lean 4.36.0 Module:** [`SophySelfDistillationVideo.lean`](./SophySelfDistillationVideo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies flow-matching masked residual velocity identity eps - ((1 - t) z + t eps) = (1 - t)(eps - z) & keyframe mask freeze/interpolation limits, 2D relational-cosine Cauchy-Schwarz bound, and non-negativity of SoPhy self-distillation losses.

- Verified 3 exact-Q self-distillation video suites confirming flow-matching residual velocity factorization, unit-circle rational parameterization, and Cauchy-Schwarz relational bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including flow_matching_residual_velocity, relational_cosine_cauchy_schwarz_2d, and interpolation_loss_weight_nonneg (ALL_ZERO_BAD)
