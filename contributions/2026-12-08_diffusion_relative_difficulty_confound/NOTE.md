# Learning from Relative Difficulty: Reducing the Sample-Noise Confound in Diffusion Models (`arXiv:2612.11542`)

- **Cycle:** `#2046` | **Contrib:** `#18557` | **Sweep:** `#20053`
- **Opportunity ID:** `OPP-2026-12-08-20083`
- **Domain:** `Diffusion Flow Matching & Confound Mitigation (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_diffusion_relative_difficulty_confound.py`](./verify_diffusion_relative_difficulty_confound.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=00d4787a7f7c772139622b43aa445555566fa58857e48f7fef6c9d56f6d8dde6`
- **Lean 4.36.0 Module:** [`lean/DiffusionRelativeDifficultyConfound.lean`](./lean/DiffusionRelativeDifficultyConfound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear rectified-flow constant velocity u_t = eps - x_0 and delta-clamped scale-invariant relative pair difficulty Delta_k.

- Verified 9 exact-Q linear flow interpolations, exact velocity invariants, and delta-clamped difficulty normalization ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including flowPoint_zero, flowPoint_diff_factor, and maxFloor_pos (ALL_ZERO_BAD)
