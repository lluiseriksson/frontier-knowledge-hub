# Sweep #27800 — Automating Meta-Learning by Learning to Map Task Distributions to Initial Weights (`arXiv:2612.09003`, Cycle #3119)

- **Date:** 2026-12-10
- **Paper:** *Automating Meta-Learning by Learning to Map Task Distributions to Initial Weights*, `arXiv:2612.09003` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25009 — `contributions/2026-12-10_meta_learn_init_map/NOTE.md`](../contributions/2026-12-10_meta_learn_init_map/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27705` | **Verifier SHA-256:** `ae44c47fce9ecfe7cb2750a6ce6876e20a731d250bc3e31cd0a2a76a5a3e6c1f`
- **Verification:** **CLEAN PASS** — `python -W error verify_meta_learn_init_map.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MetaLearnInitMap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bayesian meta-learning suites confirming symmetric hierarchical covariance trace sum, spectral floor (sigma0^2 + sigma^2)||u||^2, and scalar Woodbury variance match
- Formalized 20 Init-only Lean 4.36.0 theorems including marginal_cov_trace_decompose, scalar_marginal_var_pos, and marginal_quadratic_monotone (ALL_ZERO_BAD)
