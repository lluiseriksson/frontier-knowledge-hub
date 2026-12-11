# Sweep #30932 — Softmax Transformers Adaptively Learn Heterogeneous Functions in In-Context Nonparametric Regression (`arXiv:2612.17155`, Cycle #3581)

- **Date:** 2026-12-11
- **Paper:** *Softmax Transformers Adaptively Learn Heterogeneous Functions in In-Context Nonparametric Regression*, `arXiv:2612.17155` (`Machine Learning (stat.ML); Machine Learning (cs.LG); Statistics Theory (math.ST)`)
- **Contribution:** [#27696 — `contributions/2026-12-11_transformer_adaptive_besov_regression/NOTE.md`](../contributions/2026-12-11_transformer_adaptive_besov_regression/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30392` | **Verifier SHA-256:** `73ea51f9e81afde48552bcb55068000de5006d9a8ffff122457e3cc286cff1b3`
- **Verification:** **CLEAN PASS** — `python -W error verify_transformer_adaptive_besov_regression.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransformerAdaptiveBesovRegression.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q learning-theory suites confirming Besov adaptive-vs-linear separation, depth-10 param count factorization, and T >= N^{5/2} check
- Formalized 20 Init-only Lean 4.36.0 theorems including besov_rate_difference_identity, transformer_param_factorization, and rate_bounded_below_unity (ALL_ZERO_BAD)
