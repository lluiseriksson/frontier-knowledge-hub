# A Judge Is All You Need: Adding Control to Editing Models without Paired Data (`arXiv:2612.17229`)

- **Cycle:** `#3545` | **Contrib:** `#27660` | **Sweep:** `#30896`
- **Opportunity ID:** `OPP-2026-12-11-30356`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Graphics (cs.GR)`
- **Python Verifier (`-W error`):** [`verify_judge_control_editing_models.py`](./verify_judge_control_editing_models.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a36295e1532587812d339d4a339c5493e729800331d5f7866f3028456e0d1297`
- **Lean 4.36.0 Module:** [`JudgeControlEditingModels.lean`](./JudgeControlEditingModels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies judge-guided unpaired controllable image editing objectives (eq:total, eq:localizing, eq:relighting, eq:reposing, eq:reframing): mask partition |Omega_1| + |Omega_0|, SO(3) trace cosine bracket (tr(R) - 1)/2 in [-1, 1], and 4-modality marginal convexity.

- Verified 3 exact-Q image-editing suites confirming mask localization, SH relighting / pose weighting, and SO(3) trace bounds without paired ground-truth edits
- Formalized 20 Init-only Lean 4.36.0 theorems including rotation_trace_bounds_cleared, total_loss_ge_dmd, and marginal_convex_upper_bound (ALL_ZERO_BAD)
