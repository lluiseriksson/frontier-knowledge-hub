# FedInteract: Shapley Interactions Shape Learning Coalitions in Federated Learning (`arXiv:2612.10914`)

- **Cycle:** `#1957` | **Contrib:** `#18468` | **Sweep:** `#19964`
- **Opportunity ID:** `OPP-2026-12-08-19994`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_fedinteract_shapley_coalitions.py`](./verify_fedinteract_shapley_coalitions.py) — `CHECKS=191`, `OVERALL: ALL PASS`, `CERT_SHA256=fe5ea591c24750bd52fc49cef52fb1203af1ffacfff01ffff546b49327dae0da`
- **Lean 4.36.0 Module:** [`lean/FedInteractShapleyCoalitions.lean`](./lean/FedInteractShapleyCoalitions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Shapes federated learning coalitions via second-order Shapley Interaction Index I^{SII}({i,j}) weighting discrete coalition derivatives delta_S^v({i,j}).

- Verified 191 exact-Q Grabisch/Fujimoto weight partitions sum m_2 = 1, additive game vanishing, exact synergy recovery, and weighted coalition convexity
- Formalized 20 Init-only Lean 4.36.0 theorems including discreteDeriv2_additive_vanishes, discreteDeriv2_synergy_exact, and discreteDeriv2_linear_add (ALL_ZERO_BAD)
