# Automating Meta-Learning by Learning to Map Task Distributions to Initial Weights (`arXiv:2612.09003`)

- **Cycle:** `#3119` | **Contrib:** `#25009` | **Sweep:** `#27800`
- **Opportunity ID:** `OPP-2026-12-10-27705`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_meta_learn_init_map.py`](./verify_meta_learn_init_map.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ae44c47fce9ecfe7cb2750a6ce6876e20a731d250bc3e31cd0a2a76a5a3e6c1f`
- **Lean 4.36.0 Module:** [`MetaLearnInitMap.lean`](./MetaLearnInitMap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3-level hierarchical Linear-Gaussian marginal covariance Sigma_tilde trace decomposition eq:linear_gaussian_target, positive definiteness floor, and Woodbury variance match.

- Verified 3 exact-Q Bayesian meta-learning suites confirming symmetric hierarchical covariance trace sum, spectral floor (sigma0^2 + sigma^2)||u||^2, and scalar Woodbury variance match
- Formalized 20 Init-only Lean 4.36.0 theorems including marginal_cov_trace_decompose, scalar_marginal_var_pos, and marginal_quadratic_monotone (ALL_ZERO_BAD)
