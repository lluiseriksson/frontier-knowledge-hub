# Sweep #20053 — Learning from Relative Difficulty: Reducing the Sample-Noise Confound in Diffusion Models (`arXiv:2612.11542`, Cycle #2046)

- **Date:** 2026-12-08
- **Paper:** *Learning from Relative Difficulty: Reducing the Sample-Noise Confound in Diffusion Models*, `arXiv:2612.11542` (`Diffusion Flow Matching & Confound Mitigation (cs.CV)`)
- **Contribution:** [#18557 — `contributions/2026-12-08_diffusion_relative_difficulty_confound/NOTE.md`](../contributions/2026-12-08_diffusion_relative_difficulty_confound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20083` | **Verifier SHA-256:** `00d4787a7f7c772139622b43aa445555566fa58857e48f7fef6c9d56f6d8dde6`
- **Verification:** **CLEAN PASS** — `python -W error verify_diffusion_relative_difficulty_confound.py` -> `CHECKS=9`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffusionRelativeDifficultyConfound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 9 exact-Q linear flow interpolations, exact velocity invariants, and delta-clamped difficulty normalization ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including flowPoint_zero, flowPoint_diff_factor, and maxFloor_pos (ALL_ZERO_BAD)
