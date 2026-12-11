# Identifying Time Series with Common Transition Probability Matrices and Similar Regime Inferences in Markov-Switching Models (`arXiv:2612.15400`)

- **Cycle:** `#3439` | **Contrib:** `#27194` | **Sweep:** `#30345`
- **Opportunity ID:** `OPP-2026-12-11-30250`
- **Domain:** `Applications (stat.AP)`
- **Python Verifier (`-W error`):** [`verify_markov_switching_tpm_clustering.py`](./verify_markov_switching_tpm_clustering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eef4f8854a7be236c898fe0c870347e6bd19c29129daaa794b2476222cdf70ee`
- **Lean 4.36.0 Module:** [`MarkovSwitchingTpmClustering.lean`](./MarkovSwitchingTpmClustering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies stochastic TPM Frobenius distance clustering (0 vs 1/5 separation), regime-inference Hamming distance bounds & triangle inequality d13 <= d12 + d23, and multivariate MS parameter parsimony (36 -> 12 free parameters across K=6, J=3, G=2).

- Verified 3 exact-Q Markov-switching clustering suites confirming stochastic Frobenius metric separation, exact Hamming triangle inequality, and 3x parameter reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including frobenius_sq_nonneg, hamming_step_triangle, and cluster_parsimony_reduces_params (ALL_ZERO_BAD)
