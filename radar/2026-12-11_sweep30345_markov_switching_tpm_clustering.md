# Sweep #30345 — Identifying Time Series with Common Transition Probability Matrices and Similar Regime Inferences in Markov-Switching Models (`arXiv:2612.15400`, Cycle #3439)

- **Date:** 2026-12-11
- **Paper:** *Identifying Time Series with Common Transition Probability Matrices and Similar Regime Inferences in Markov-Switching Models*, `arXiv:2612.15400` (`Applications (stat.AP)`)
- **Contribution:** [#27194 — `contributions/2026-12-11_markov_switching_tpm_clustering/NOTE.md`](../contributions/2026-12-11_markov_switching_tpm_clustering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30250` | **Verifier SHA-256:** `eef4f8854a7be236c898fe0c870347e6bd19c29129daaa794b2476222cdf70ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_markov_switching_tpm_clustering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MarkovSwitchingTpmClustering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Markov-switching clustering suites confirming stochastic Frobenius metric separation, exact Hamming triangle inequality, and 3x parameter reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including frobenius_sq_nonneg, hamming_step_triangle, and cluster_parsimony_reduces_params (ALL_ZERO_BAD)
