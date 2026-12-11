# Sweep #30896 — A Judge Is All You Need: Adding Control to Editing Models without Paired Data (`arXiv:2612.17229`, Cycle #3545)

- **Date:** 2026-12-11
- **Paper:** *A Judge Is All You Need: Adding Control to Editing Models without Paired Data*, `arXiv:2612.17229` (`Computer Vision and Pattern Recognition (cs.CV); Graphics (cs.GR)`)
- **Contribution:** [#27660 — `contributions/2026-12-11_judge_control_editing_models/NOTE.md`](../contributions/2026-12-11_judge_control_editing_models/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30356` | **Verifier SHA-256:** `a36295e1532587812d339d4a339c5493e729800331d5f7866f3028456e0d1297`
- **Verification:** **CLEAN PASS** — `python -W error verify_judge_control_editing_models.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JudgeControlEditingModels.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q image-editing suites confirming mask localization, SH relighting / pose weighting, and SO(3) trace bounds without paired ground-truth edits
- Formalized 20 Init-only Lean 4.36.0 theorems including rotation_trace_bounds_cleared, total_loss_ge_dmd, and marginal_convex_upper_bound (ALL_ZERO_BAD)
