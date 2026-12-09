# lightRF: Accelerating Random Forests with Continuous Optimization (`arXiv:2612.10101`)

- **Cycle:** `#2697` | **Contrib:** `#22302` | **Sweep:** `#24708`
- **Opportunity ID:** `OPP-2026-12-09-24613`
- **Domain:** `Machine Learning, Random Forests & Exact CART Splitting (stat.ML, cs.LG, stat.ME)`
- **Python Verifier (`-W error`):** [`verify_lightrf_cart_anova.py`](./verify_lightrf_cart_anova.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=00ae5d1deb6b412cd66ab8c08d81fdb85893208311804c360b6ba978ea153130`
- **Lean 4.36.0 Module:** [`lean/LightRfCartAnova.lean`](./lean/LightRfCartAnova.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact CART ANOVA decomposition Delta_REG(k) = (k*(n-k)/n)*(Y_L - Y_R)^2 and argmax Delta_REG == argmin RSS across all splits.

- Verified 3 exact-Q exhaustive CART ANOVA split decompositions, normalized G_n(tau) = tau*(1-tau)*diff^2, and argmin-RSS equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including anova_gain_nonneg, split_weight_quarter_bound, and anova_symmetric_split (ALL_ZERO_BAD)
