# RAIL-GAD: Relation-Aware Inconsistency Learning for Cross-Domain Zero-Shot Node Anomaly Detection on Multiplex Graphs (`arXiv:2612.08801`)

- **Cycle:** `#3197` | **Contrib:** `#25452` | **Sweep:** `#28323`
- **Opportunity ID:** `OPP-2026-12-10-28228`
- **Domain:** `Machine Learning / Social and Information Networks (cs.LG; cs.SI)`
- **Python Verifier (`-W error`):** [`verify_rail_gad_multiplex.py`](./verify_rail_gad_multiplex.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=65450efba78c4803bf2e2e04a4511f41ac8ea72ddbb7556e28138bc92549d3a7`
- **Lean 4.36.0 Module:** [`RailGadMultiplex.lean`](./RailGadMultiplex.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies leave-one-out relation attention simplex normalization eq:attention1/eq:attention2, row-stochastic multiplex adjacency propagation H_r, and inconsistency score norm ||z_r - bar_z_{(-r)}||^2.

- Verified 3 exact-Q multiplex-graph suites confirming complement relation attention [1/6, 5/6], exact normalized propagation, and discrepancy score 25/18
- Formalized 20 Init-only Lean 4.36.0 theorems including leave_one_out_weights_sum_one, inconsistency_norm_nonneg, and row_stochastic_sum_invariant (ALL_ZERO_BAD)
