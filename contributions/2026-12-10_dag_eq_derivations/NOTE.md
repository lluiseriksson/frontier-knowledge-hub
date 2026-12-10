# Consistency of DAG-like Equational Derivations and of Propositional Logic with Recursive Definitions in Bounded Arithmetic (`arXiv:2612.09010`)

- **Cycle:** `#3114` | **Contrib:** `#25004` | **Sweep:** `#27795`
- **Opportunity ID:** `OPP-2026-12-10-27700`
- **Domain:** `Logic / Logic in Computer Science (math.LO; cs.LO)`
- **Python Verifier (`-W error`):** [`verify_dag_eq_derivations.py`](./verify_dag_eq_derivations.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c6fa3aa5148da4aeaa0a8107a676a5aa1c0586a1776833e49369158b4cafdf67`
- **Lean 4.36.0 Module:** [`DagEqDerivations.lean`](./DagEqDerivations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Cobham binary recursion semantics & DCon 0 != 1 separation eq:nice-rec/eq:dcon, DAG rewrite height termination s12:lem-ht, and polynomial DAG-vs-tree size compression.

- Verified 3 exact bounded-arithmetic suites confirming parity separation of 0x vs 1x constructors, strict height descent < #ST(D), and DAG node compression vs exponential tree unfolding
- Formalized 20 Init-only Lean 4.36.0 theorems including bit_parity_separates_constructors, dag_nodes_le_tree_nodes, and rewrite_height_strict_decrease (ALL_ZERO_BAD)
