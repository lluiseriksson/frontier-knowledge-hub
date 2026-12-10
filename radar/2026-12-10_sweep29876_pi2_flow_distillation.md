# Sweep #29876 — pi^2-Flow: Analyzing and Improving pi-Flow (`arXiv:2612.15428`, Cycle #3415)

- **Date:** 2026-12-10
- **Paper:** *pi^2-Flow: Analyzing and Improving pi-Flow*, `arXiv:2612.15428` (`Computer Vision and Pattern Recognition (cs.CV); Machine Learning (cs.LG)`)
- **Contribution:** [#26785 — `contributions/2026-12-10_pi2_flow_distillation/NOTE.md`](../contributions/2026-12-10_pi2_flow_distillation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29781` | **Verifier SHA-256:** `a2047f499ff077c6a9ce2007a011bd778bc3fcfa450d5564280a0f251cc0677d`
- **Verification:** **CLEAN PASS** — `python -W error verify_pi2_flow_distillation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Pi2FlowDistillation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q few-step flow distillation suites confirming time-shift schedule deltas summing to 1, CFG affine weight invariance, and stage-2 trajectory loss
- Formalized 20 Init-only Lean 4.36.0 theorems including sigma_telescoping_deltas, cfg_blend_affine_identity, and shift_denom_pos (ALL_ZERO_BAD)
