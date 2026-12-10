# ECOS: Exploration-Calibrated On-Policy Self-Distillation for Test-Time RL (`arXiv:2612.09310`)

- **Cycle:** `#3010` | **Contrib:** `#24525` | **Sweep:** `#27246`
- **Opportunity ID:** `OPP-2026-12-10-27151`
- **Domain:** `Machine Learning & Reinforcement Learning (cs.LG; cs.CL)`
- **Python Verifier (`-W error`):** [`verify_ecos_flux.py`](./verify_ecos_flux.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f2962bcd1b4222de6805e00c5cf3a0364c061834741a2ff18552538025be2c65`
- **Lean 4.36.0 Module:** [`ECOSDistillationFlux.lean`](./ECOSDistillationFlux.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies causal entropy flux baseline invariance eq:flux / eq:logit-response sum <g - c*1, q - p> = <g, q - p>, log-ratio extrapolation fixed point eq:ext-target, and zero-sum token score centering eq:causal-gradient plus chi-square KL nonnegativity.

- Verified 3 exact-Q suites covering probability tangent baseline invariance, log-ratio teacher extrapolation monotonicity, and causal gradient score centering
- Formalized 20 Init-only Lean 4.36.0 theorems including flux_baseline_invariant_three, simplex_tangent_sum_zero_three, and chi2_term_nonneg (ALL_ZERO_BAD)
