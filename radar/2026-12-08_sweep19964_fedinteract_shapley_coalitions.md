# Sweep #19964 — FedInteract: Shapley Interactions Shape Learning Coalitions in Federated Learning (`arXiv:2612.10914`, Cycle #1957)

- **Date:** 2026-12-08
- **Paper:** *FedInteract: Shapley Interactions Shape Learning Coalitions in Federated Learning*, `arXiv:2612.10914` (`Machine Learning (cs.LG)`)
- **Contribution:** [#18468 — `contributions/2026-12-08_fedinteract_shapley_coalitions/NOTE.md`](../contributions/2026-12-08_fedinteract_shapley_coalitions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19994` | **Verifier SHA-256:** `fe5ea591c24750bd52fc49cef52fb1203af1ffacfff01ffff546b49327dae0da`
- **Verification:** **CLEAN PASS** — `python -W error verify_fedinteract_shapley_coalitions.py` -> `CHECKS=191`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FedInteractShapleyCoalitions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 191 exact-Q Grabisch/Fujimoto weight partitions sum m_2 = 1, additive game vanishing, exact synergy recovery, and weighted coalition convexity
- Formalized 20 Init-only Lean 4.36.0 theorems including discreteDeriv2_additive_vanishes, discreteDeriv2_synergy_exact, and discreteDeriv2_linear_add (ALL_ZERO_BAD)
