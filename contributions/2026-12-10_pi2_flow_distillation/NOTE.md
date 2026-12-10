# pi^2-Flow: Analyzing and Improving pi-Flow (`arXiv:2612.15428`)

- **Cycle:** `#3415` | **Contrib:** `#26785` | **Sweep:** `#29876`
- **Opportunity ID:** `OPP-2026-12-10-29781`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_pi2_flow_distillation.py`](./verify_pi2_flow_distillation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a2047f499ff077c6a9ce2007a011bd778bc3fcfa450d5564280a0f251cc0677d`
- **Lean 4.36.0 Module:** [`Pi2FlowDistillation.lean`](./Pi2FlowDistillation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shifted time schedule sigma_k = lam*r_k/(1 + (lam - 1)*r_k) monotonicity & telescoping delta summation, CFG affine blend identity v_neg + w*(v_pos - v_neg) = (1 - w)*v_neg + w*v_pos, and progressive 4-NFE -> 2-NFE fixed-trajectory loss (eq:stage2_loss).

- Verified 3 exact-Q few-step flow distillation suites confirming time-shift schedule deltas summing to 1, CFG affine weight invariance, and stage-2 trajectory loss
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_telescoping_deltas, cfg_blend_affine_identity, and shift_denom_pos (ALL_ZERO_BAD)
