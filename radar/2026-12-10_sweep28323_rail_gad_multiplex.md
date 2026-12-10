# Sweep #28323 — RAIL-GAD: Relation-Aware Inconsistency Learning for Cross-Domain Zero-Shot Node Anomaly Detection on Multiplex Graphs (`arXiv:2612.08801`, Cycle #3197)

- **Date:** 2026-12-10
- **Paper:** *RAIL-GAD: Relation-Aware Inconsistency Learning for Cross-Domain Zero-Shot Node Anomaly Detection on Multiplex Graphs*, `arXiv:2612.08801` (`Machine Learning / Social and Information Networks (cs.LG; cs.SI)`)
- **Contribution:** [#25452 — `contributions/2026-12-10_rail_gad_multiplex/NOTE.md`](../contributions/2026-12-10_rail_gad_multiplex/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28228` | **Verifier SHA-256:** `65450efba78c4803bf2e2e04a4511f41ac8ea72ddbb7556e28138bc92549d3a7`
- **Verification:** **CLEAN PASS** — `python -W error verify_rail_gad_multiplex.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RailGadMultiplex.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multiplex-graph suites confirming complement relation attention [1/6, 5/6], exact normalized propagation, and discrepancy score 25/18
- Formalized 20 Init-only Lean 4.36.0 theorems including leave_one_out_weights_sum_one, inconsistency_norm_nonneg, and row_stochastic_sum_invariant (ALL_ZERO_BAD)
