# Sweep #19796 — Closed-Walk Criteria for Equations and Inequalities on Graphs (`arXiv:2612.11522`, Cycle #1789)

- **Date:** 2026-12-08
- **Paper:** *Closed-Walk Criteria for Equations and Inequalities on Graphs*, `arXiv:2612.11522` (`Discrete Mathematics & Ordered Algebraic Systems (cs.DM, math.CO)`)
- **Contribution:** [#18300 — `contributions/2026-12-08_closed_walk_criteria_graphs/NOTE.md`](../contributions/2026-12-08_closed_walk_criteria_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19826` | **Verifier SHA-256:** `6ada75e79d6d045577ee0fa9d15b915ef475541eeabc29028440441db92d5ad2`
- **Verification:** **CLEAN PASS** — `python -W error verify_closed_walk_criteria_graphs.py` -> `CHECKS=15`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClosedWalkCriteriaGraphs.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Bellman-Ford longest-path potential reconstruction on feasible systems and explicit positive-weight closed-walk certificates on infeasible mixed systems over Q
- Formalized 20 Init-only Lean 4.36.0 theorems for lax/difference/reversed constraint equivalence, closed-walk nonpositivity obstructions, and potential shift invariance (ALL_ZERO_BAD)
