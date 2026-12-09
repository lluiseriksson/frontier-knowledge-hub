# Population Theory for Conditional-Mean Dimension Reduction under Invariant Radon Domination (`arXiv:2612.10869`)

- **Cycle:** `#2375` | **Contrib:** `#20111` | **Sweep:** `#22162`
- **Opportunity ID:** `OPP-2026-12-09-22192`
- **Domain:** `Conditional-Mean Sufficient Dimension Reduction & L2 Risk (math.ST)`
- **Python Verifier (`-W error`):** [`verify_cond_mean_dim_reduction_risk.py`](./verify_cond_mean_dim_reduction_risk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b378f151a1857a8069258995c222d1518249101d6e1329b4332aa67248232cba`
- **Lean 4.36.0 Module:** [`lean/CondMeanDimReductionRisk.lean`](./lean/CondMeanDimReductionRisk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal conditional-expectation L2 risk decomposition E|Y-h|^2 = V(S) + E|E[Y|Z]-h|^2 >= V(S) and Bayes optimality.

- Verified 3 exact-Q conditional-mean Pythagorean risk, Bayes attainment, and Radon mixture variance decomposition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sqErr2_decompose, sqErr2_bayes_lower_bound, and clusterVarScaled_twice_bayes (ALL_ZERO_BAD)
