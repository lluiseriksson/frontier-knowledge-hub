# Sweep #24708 — lightRF: Accelerating Random Forests with Continuous Optimization (`arXiv:2612.10101`, Cycle #2697)

- **Date:** 2026-12-09
- **Paper:** *lightRF: Accelerating Random Forests with Continuous Optimization*, `arXiv:2612.10101` (`Machine Learning, Random Forests & Exact CART Splitting (stat.ML, cs.LG, stat.ME)`)
- **Contribution:** [#22302 — `contributions/2026-12-09_lightrf_cart_anova/NOTE.md`](../contributions/2026-12-09_lightrf_cart_anova/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24613` | **Verifier SHA-256:** `00ae5d1deb6b412cd66ab8c08d81fdb85893208311804c360b6ba978ea153130`
- **Verification:** **CLEAN PASS** — `python -W error verify_lightrf_cart_anova.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LightRfCartAnova.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exhaustive CART ANOVA split decompositions, normalized G_n(tau) = tau*(1-tau)*diff^2, and argmin-RSS equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including anova_gain_nonneg, split_weight_quarter_bound, and anova_symmetric_split (ALL_ZERO_BAD)
