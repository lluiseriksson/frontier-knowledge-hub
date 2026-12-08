# Closed-Walk Criteria for Equations and Inequalities on Graphs (`arXiv:2612.11522`)

- **Cycle:** `#1789` | **Contrib:** `#18300` | **Sweep:** `#19796`
- **Opportunity ID:** `OPP-2026-12-08-19826`
- **Domain:** `Discrete Mathematics & Ordered Algebraic Systems (cs.DM, math.CO)`
- **Python Verifier (`-W error`):** [`verify_closed_walk_criteria_graphs.py`](./verify_closed_walk_criteria_graphs.py) — `CHECKS=15`, `OVERALL: ALL PASS`, `CERT_SHA256=6ada75e79d6d045577ee0fa9d15b915ef475541eeabc29028440441db92d5ad2`
- **Lean 4.36.0 Module:** [`lean/ClosedWalkCriteriaGraphs.lean`](./lean/ClosedWalkCriteriaGraphs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves finite graph systems of =, >=, <= difference constraints over linearly ordered abelian groups are solvable iff no reversed-augmented closed walk has strictly positive weight.

- Verified exact Bellman-Ford longest-path potential reconstruction on feasible systems and explicit positive-weight closed-walk certificates on infeasible mixed systems over Q
- Formalized 20 Init-only Lean 4.36.0 theorems for lax/difference/reversed constraint equivalence, closed-walk nonpositivity obstructions, and potential shift invariance (ALL_ZERO_BAD)
