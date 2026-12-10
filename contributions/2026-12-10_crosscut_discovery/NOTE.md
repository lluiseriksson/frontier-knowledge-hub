# Crosscut Model for Discovery and Insight (`arXiv:2612.09146`)

- **Cycle:** `#3058` | **Contrib:** `#24573` | **Sweep:** `#27294`
- **Opportunity ID:** `OPP-2026-12-10-27199`
- **Domain:** `Artificial Intelligence & Discrete Mathematics (cs.AI; cs.DM; cs.SI)`
- **Python Verifier (`-W error`):** [`verify_crosscut_discovery.py`](./verify_crosscut_discovery.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a82e0102d91d152fd48ea1a7f514b8cbd7b303a5f75067314c66656f35a84ff7`
- **Lean 4.36.0 Module:** [`CrosscutDiscovery.lean`](./CrosscutDiscovery.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies graph accessibility monotonicity sig(J|G) >= 0 lem:mono, exact span contribution sum lem:span, cross/within decomposition sig = sig_cross + sig_circ eq:within-part, and regression weight W in [0,1].

- Verified 3 exact-Q graph-distance and regression-variance suites over shortest-path matrices confirming span gain equality and nonnegative cross/within split
- Formalized 20 Init-only Lean 4.36.0 theorems including span_diff_factorization, span_term_nonneg, and regression_weight_le_one_num (ALL_ZERO_BAD)
