# Sweep #30934 — When can entmax be sampled by additive score noise? (`arXiv:2612.17151`, Cycle #3583)

- **Date:** 2026-12-11
- **Paper:** *When can entmax be sampled by additive score noise?*, `arXiv:2612.17151` (`Machine Learning (stat.ML); Machine Learning (cs.LG); Probability (math.PR)`)
- **Contribution:** [#27698 — `contributions/2026-12-11_entmax_additive_score_noise/NOTE.md`](../contributions/2026-12-11_entmax_additive_score_noise/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30394` | **Verifier SHA-256:** `dc2b660fc9e24c872a9a913ac57a5fd8edc8a85c54defbcc0c9cc275dddad038`
- **Verification:** **CLEAN PASS** — `python -W error verify_entmax_additive_score_noise.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EntmaxAdditiveScoreNoise.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q entmax suites confirming N=4 1.5-entmax SOS polynomial positivity, ternary edge sampling F_xy > 0, and 1/64 four-choice error bound
- Formalized 20 Init-only Lean 4.36.0 theorems including sos_term_product_diff_sq_nonneg, sos_four_uniform_value_24, and sparsemax_n4_uniform_error_64 (ALL_ZERO_BAD)
