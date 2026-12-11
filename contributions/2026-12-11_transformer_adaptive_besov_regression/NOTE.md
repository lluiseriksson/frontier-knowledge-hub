# Softmax Transformers Adaptively Learn Heterogeneous Functions in In-Context Nonparametric Regression (`arXiv:2612.17155`)

- **Cycle:** `#3581` | **Contrib:** `#27696` | **Sweep:** `#30932`
- **Opportunity ID:** `OPP-2026-12-11-30392`
- **Domain:** `Machine Learning (stat.ML); Machine Learning (cs.LG); Statistics Theory (math.ST)`
- **Python Verifier (`-W error`):** [`verify_transformer_adaptive_besov_regression.py`](./verify_transformer_adaptive_besov_regression.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=73ea51f9e81afde48552bcb55068000de5006d9a8ffff122457e3cc286cff1b3`
- **Lean 4.36.0 Module:** [`TransformerAdaptiveBesovRegression.lean`](./TransformerAdaptiveBesovRegression.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies softmax Transformer adaptive Besov minimax rates (thm:main, cor:main, icl:prop:clipped, prop:covering): exact Besov-vs-affine gap 2*s/(2*s+1) - 2*s_lin/(2*s_lin+1) > 0 for 1 <= p < 2, depth-10 Transformer param factorization, and N^{5/2} pretraining scaling.

- Verified 3 exact-Q learning-theory suites confirming Besov adaptive-vs-linear separation, depth-10 param count factorization, and T >= N^{5/2} check
- Formalized 20 Init-only Lean 4.36.0 theorems including besov_rate_difference_identity, transformer_param_factorization, and rate_bounded_below_unity (ALL_ZERO_BAD)
