# When can entmax be sampled by additive score noise? (`arXiv:2612.17151`)

- **Cycle:** `#3583` | **Contrib:** `#27698` | **Sweep:** `#30934`
- **Opportunity ID:** `OPP-2026-12-11-30394`
- **Domain:** `Machine Learning (stat.ML); Machine Learning (cs.LG); Probability (math.PR)`
- **Python Verifier (`-W error`):** [`verify_entmax_additive_score_noise.py`](./verify_entmax_additive_score_noise.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc2b660fc9e24c872a9a913ac57a5fd8edc8a85c54defbcc0c9cc275dddad038`
- **Lean 4.36.0 Module:** [`EntmaxAdditiveScoreNoise.lean`](./EntmaxAdditiveScoreNoise.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sparse entmax argmax-noise representability & impossibility bounds (thm:main, eq:three, eq:squares): N=4 1.5-entmax sum-of-squares positivity polynomial (24 at uniform), N=3 sparsemax F_xy > 0, and N=4 sparsemax uniform error >= 1/64.

- Verified 3 exact-Q entmax suites confirming N=4 1.5-entmax SOS polynomial positivity, ternary edge sampling F_xy > 0, and 1/64 four-choice error bound
- Formalized 20 Init-only Lean 4.36.0 theorems including sos_term_product_diff_sq_nonneg, sos_four_uniform_value_24, and sparsemax_n4_uniform_error_64 (ALL_ZERO_BAD)
