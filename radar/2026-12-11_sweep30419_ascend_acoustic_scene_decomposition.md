# Sweep #30419 — Learning Acoustic Scene Decomposition (`arXiv:2612.17263`, Cycle #3513)

- **Date:** 2026-12-11
- **Paper:** *Learning Acoustic Scene Decomposition*, `arXiv:2612.17263` (`Sound (cs.SD); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`)
- **Contribution:** [#27268 — `contributions/2026-12-11_ascend_acoustic_scene_decomposition/NOTE.md`](../contributions/2026-12-11_ascend_acoustic_scene_decomposition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30324` | **Verifier SHA-256:** `d82b8db7625c92b3c3317264ca6ca3aa9f71a925772b07a4a4d7882bf654769b`
- **Verification:** **CLEAN PASS** — `python -W error verify_ascend_acoustic_scene_decomposition.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AscendAcousticSceneDecomposition.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q acoustic-inverse suites confirming exact discrete convolution linearity, convex CGS time/frequency blending, and diffusion noise schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including conv_length_formula, cgs_gradient_identity_on_equal, and guidance_step_subtract_nonneg (ALL_ZERO_BAD)
