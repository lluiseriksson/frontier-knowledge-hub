# An alternative approach to nonlocality: The one-sided Bell polytope (`arXiv:2612.17107`)

- **Cycle:** `#3607` | **Contrib:** `#27722` | **Sweep:** `#30958`
- **Opportunity ID:** `OPP-2026-12-11-30418`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_one_sided_bell_polytope.py`](./verify_one_sided_bell_polytope.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=39093f5103b6ef9f27e8a63cfb0b64a6974dbe6890ae4059508e00bfc95f0900`
- **Lean 4.36.0 Module:** [`OneSidedBellPolytope.lean`](./OneSidedBellPolytope.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies one-sided Bell polytope zonotope/Minkowski characterization & noisy-Pauli incompatibility-vs-nonlocality threshold gap (eq:zonotope, eq:binary_criterion, eq:example_points): concrete v_1^{(1)} zonotope decomposition, explicit facet violation 1/10 > 0, and strict squared visibility gap 1/3 < (3/5)^2 < 1/2.

- Verified 3 exact-Q Bell-polytope suites confirming zonotope membership, explicit marginalized q-contradiction, and strict 1/sqrt(3) vs 1/sqrt(2) visibility separation
- Formalized 20 Init-only Lean 4.36.0 theorems including intermediate_visibility_three_fifths, marginalized_q_contradiction, and deterministic_vector_entry_binary (ALL_ZERO_BAD)
