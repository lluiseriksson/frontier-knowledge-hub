# ORCA: The Objective Reduction Community Algorithm for nonlinear many-objective optimization problems (`arXiv:2612.08311`)

- **Cycle:** `#3349` | **Contrib:** `#25934` | **Sweep:** `#28920`
- **Opportunity ID:** `OPP-2026-12-10-28825`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_orca_objective_reduction.py`](./verify_orca_objective_reduction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3d2d74303f8507c1b8e6578768d589ac4227a5a0ce141c052988a94f803d9fe0`
- **Lean 4.36.0 Module:** [`OrcaObjectiveReduction.lean`](./OrcaObjectiveReduction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal objective projection (c_{ik}^P)^T a_k = 0 and Pythagorean decomposition ||c_i||^2 = 14 (eq:linear_projection), source/treatment/sink flow conservation and purity bounds (eq:si_source_balance, eq:si_purity), and cosine conflict S^2 = 2/27 <= 1.

- Verified 3 exact-Q many-objective optimization suites confirming exact orthogonal projection splitting, flow purity inequalities, and cosine bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pythagorean_projection_split, source_balance_conservation, and sink_purity_slack (ALL_ZERO_BAD)
