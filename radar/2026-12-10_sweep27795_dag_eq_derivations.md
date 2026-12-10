# Sweep #27795 — Consistency of DAG-like Equational Derivations and of Propositional Logic with Recursive Definitions in Bounded Arithmetic (`arXiv:2612.09010`, Cycle #3114)

- **Date:** 2026-12-10
- **Paper:** *Consistency of DAG-like Equational Derivations and of Propositional Logic with Recursive Definitions in Bounded Arithmetic*, `arXiv:2612.09010` (`Logic / Logic in Computer Science (math.LO; cs.LO)`)
- **Contribution:** [#25004 — `contributions/2026-12-10_dag_eq_derivations/NOTE.md`](../contributions/2026-12-10_dag_eq_derivations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27700` | **Verifier SHA-256:** `c6fa3aa5148da4aeaa0a8107a676a5aa1c0586a1776833e49369158b4cafdf67`
- **Verification:** **CLEAN PASS** — `python -W error verify_dag_eq_derivations.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DagEqDerivations.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact bounded-arithmetic suites confirming parity separation of 0x vs 1x constructors, strict height descent < #ST(D), and DAG node compression vs exponential tree unfolding
- Formalized 20 Init-only Lean 4.36.0 theorems including bit_parity_separates_constructors, dag_nodes_le_tree_nodes, and rewrite_height_strict_decrease (ALL_ZERO_BAD)
