# A new look at forests: the double bootstrap random forest (`arXiv:2612.09941`)

- **Cycle:** `#2766` | **Contrib:** `#22786` | **Sweep:** `#25222`
- **Opportunity ID:** `OPP-2026-12-09-25127`
- **Domain:** `Statistics Theory, Double Bootstrap Random Forests (math.ST)`
- **Python Verifier (`-W error`):** [`verify_double_bootstrap_forest.py`](./verify_double_bootstrap_forest.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=638c2793c988ba697ced198638f3fa3bfe4d604ed74a95e2e88e252942f64c6f`
- **Lean 4.36.0 Module:** [`lean/DoubleBootstrapRandomForest.lean`](./lean/DoubleBootstrapRandomForest.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bagged-vs-conditional measure equality (23/6), discrete pairwise conditional variance (139/18 >= 0), and multinomial OOB variance (2/3).

- Verified 3 exact-Q suites covering bagged conditional measure equivalence (23/6), empirical variance factorization (139/18), and N=3 bootstrap var (2/3)
- Formalized 20 Init-only Lean 4.36.0 theorems including empVarCleared2_eq_factor, jensen_variance_ineq, and treePredNum_bound_upper (ALL_ZERO_BAD)
