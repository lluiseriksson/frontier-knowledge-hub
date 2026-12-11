# Classifying maximum likelihood estimates of linear combinations in binomial and Poisson regression (`arXiv:2612.17104`)

- **Cycle:** `#3609` | **Contrib:** `#27724` | **Sweep:** `#30960`
- **Opportunity ID:** `OPP-2026-12-11-30420`
- **Domain:** `Statistics Methodology (stat.ME); Applications (stat.AP)`
- **Python Verifier (`-W error`):** [`verify_glm_mle_linear_classification.py`](./verify_glm_mle_linear_classification.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5051e2ddd8856e05fe2d34b12cb3d03753fe8ddeaa72a0723c9520bc868d76eb`
- **Lean 4.36.0 Module:** [`GlmMleLinearClassification.lean`](./GlmMleLinearClassification.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dual-LP classification (L_a, U_a) of linear parameter functionals theta = a^T beta in binomial/Poisson/multinomial GLMs (eq:lps, thm:lps, eq:lp-konis, eq:lp-max-min): complete 4-regime trichotomy (finite L_a=U_a=0, +-inf half-rays, indeterminate L_a<0<U_a), Konis minimax lower bound sum >= k*T, and Poisson-multinomial odds recovery.

- Verified 3 exact-Q GLM-optimization suites confirming the 4 LP regimes, Konis sum-vs-minimax duality bound, and exact Poisson-multinomial log-odds weights
- Formalized 20 Init-only Lean 4.36.0 theorems including konis_sum_ge_k_min, box_negation_symmetry, and lp_bounds_ordered (ALL_ZERO_BAD)
