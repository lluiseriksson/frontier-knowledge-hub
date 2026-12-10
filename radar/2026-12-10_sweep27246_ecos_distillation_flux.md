# Sweep #27246 — ECOS: Exploration-Calibrated On-Policy Self-Distillation for Test-Time RL (`arXiv:2612.09310`, Cycle #3010)

- **Date:** 2026-12-10
- **Paper:** *ECOS: Exploration-Calibrated On-Policy Self-Distillation for Test-Time RL*, `arXiv:2612.09310` (`Machine Learning & Reinforcement Learning (cs.LG; cs.CL)`)
- **Contribution:** [#24525 — `contributions/2026-12-10_ecos_distillation_flux/NOTE.md`](../contributions/2026-12-10_ecos_distillation_flux/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27151` | **Verifier SHA-256:** `f2962bcd1b4222de6805e00c5cf3a0364c061834741a2ff18552538025be2c65`
- **Verification:** **CLEAN PASS** — `python -W error verify_ecos_flux.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ECOSDistillationFlux.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering probability tangent baseline invariance, log-ratio teacher extrapolation monotonicity, and causal gradient score centering
- Formalized 20 Init-only Lean 4.36.0 theorems including flux_baseline_invariant_three, simplex_tangent_sum_zero_three, and chi2_term_nonneg (ALL_ZERO_BAD)
