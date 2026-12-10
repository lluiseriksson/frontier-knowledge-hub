# Sweep #25222 — A new look at forests: the double bootstrap random forest (`arXiv:2612.09941`, Cycle #2766)

- **Date:** 2026-12-09
- **Paper:** *A new look at forests: the double bootstrap random forest*, `arXiv:2612.09941` (`Statistics Theory, Double Bootstrap Random Forests (math.ST)`)
- **Contribution:** [#22786 — `contributions/2026-12-09_double_bootstrap_random_forest/NOTE.md`](../contributions/2026-12-09_double_bootstrap_random_forest/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25127` | **Verifier SHA-256:** `638c2793c988ba697ced198638f3fa3bfe4d604ed74a95e2e88e252942f64c6f`
- **Verification:** **CLEAN PASS** — `python -W error verify_double_bootstrap_forest.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DoubleBootstrapRandomForest.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering bagged conditional measure equivalence (23/6), empirical variance factorization (139/18), and N=3 bootstrap var (2/3)
- Formalized 20 Init-only Lean 4.36.0 theorems including empVarCleared2_eq_factor, jensen_variance_ineq, and treePredNum_bound_upper (ALL_ZERO_BAD)
