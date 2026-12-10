# Sweep #26241 — Residence and Escape in Stochastic AdamW (`arXiv:2612.09576`, Cycle #2895)

- **Date:** 2026-12-10
- **Paper:** *Residence and Escape in Stochastic AdamW*, `arXiv:2612.09576` (`Machine Learning & Stochastic Optimization (cs.LG / math.OC)`)
- **Contribution:** [#23660 — `contributions/2026-12-10_stochastic_adamw_residence/NOTE.md`](../contributions/2026-12-10_stochastic_adamw_residence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26146` | **Verifier SHA-256:** `6f696c3e1a61e5f66d0d8d5e47559e1df2914d4d07485a3f73f0a5d2d1ce1d29`
- **Verification:** **CLEAN PASS** — `python -W error verify_adamw_residence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StochasticAdamWResidence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering mini-batch second-moment decomposition, bias-correction [0,1] monotonicity, and p=2 noise-norm remainder bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including two_point_second_moment_variance, discrete_correction_step_identity, and noise_norm_p2_majorized (ALL_ZERO_BAD)
