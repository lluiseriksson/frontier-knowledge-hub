# Gadgets and Gizmos: A Formal Model of Simulation in the Gadget Framework for Motion Planning (`arXiv:2612.10147`)

- **Cycle:** `#2675` | **Contrib:** `#21910` | **Sweep:** `#24241`
- **Opportunity ID:** `OPP-2026-12-09-24146`
- **Domain:** `Computational Complexity & Motion Planning, Gizmo Framework (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_gadget_gizmo_simulation.py`](./verify_gadget_gizmo_simulation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c356a4473d13930d679c0f3a88184f82936c326869427e910d27bc9d77ee6898`
- **Lean 4.36.0 Module:** [`lean/GadgetGizmoSimulation.lean`](./lean/GadgetGizmoSimulation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies gizmo quotient lifting G/~, traversal non-closure of reversibility G[X], path transitivity, and tensor product associativity.

- Verified 3 exact-combinatorial gizmo quotient lifting, reversible-gadget transition G[X] asymmetry, and tensor state associativity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including tensor_assoc_states, restriction_tensor_additive, and quotient_tensor_projection (ALL_ZERO_BAD)
