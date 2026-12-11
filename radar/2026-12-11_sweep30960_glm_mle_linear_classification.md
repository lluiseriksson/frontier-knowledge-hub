# Sweep #30960 — Classifying maximum likelihood estimates of linear combinations in binomial and Poisson regression (`arXiv:2612.17104`, Cycle #3609)

- **Date:** 2026-12-11
- **Paper:** *Classifying maximum likelihood estimates of linear combinations in binomial and Poisson regression*, `arXiv:2612.17104` (`Statistics Methodology (stat.ME); Applications (stat.AP)`)
- **Contribution:** [#27724 — `contributions/2026-12-11_glm_mle_linear_classification/NOTE.md`](../contributions/2026-12-11_glm_mle_linear_classification/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30420` | **Verifier SHA-256:** `5051e2ddd8856e05fe2d34b12cb3d03753fe8ddeaa72a0723c9520bc868d76eb`
- **Verification:** **CLEAN PASS** — `python -W error verify_glm_mle_linear_classification.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GlmMleLinearClassification.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q GLM-optimization suites confirming the 4 LP regimes, Konis sum-vs-minimax duality bound, and exact Poisson-multinomial log-odds weights
- Formalized 20 Init-only Lean 4.36.0 theorems including konis_sum_ge_k_min, box_negation_symmetry, and lp_bounds_ordered (ALL_ZERO_BAD)
