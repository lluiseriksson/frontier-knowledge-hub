# Decentralized Planning-Coordination Refinement via Exploration of Temporary Constraint Violations (`arXiv:2612.11549`)

- **Cycle:** `#2051` | **Contrib:** `#18562` | **Sweep:** `#20058`
- **Opportunity ID:** `OPP-2026-12-08-20088`
- **Domain:** `Decentralized Multiagent Planning & Feasibility (cs.MA)`
- **Python Verifier (`-W error`):** [`verify_iepos_feasible_planning_discomfort_bounds.py`](./verify_iepos_feasible_planning_discomfort_bounds.py) — `CHECKS=20`, `OVERALL: ALL PASS`, `CERT_SHA256=975674b51f1ab13a8e82d48966943ad1c491918a35b5f81bf874fed360c88bac`
- **Lean 4.36.0 Module:** [`lean/IeposFeasiblePlanningDiscomfortBounds.lean`](./lean/IeposFeasiblePlanningDiscomfortBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies anytime global-feasibility preservation in I-EPOS+ reference updates, clipped path discomfort in [0, 1], and convex global-local objective enclosure.

- Verified 20 exact-Q anytime feasibility proposal streams, clipped delay discomfort metrics, and beta-convex objectives J_beta
- Formalized 20 Init-only Lean 4.36.0 theorems including updateRef_preserves_zero_viol, clipUnit_nonneg, and compassObj_diag (ALL_ZERO_BAD)
