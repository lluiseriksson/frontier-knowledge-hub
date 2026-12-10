# Annihilators and regular ideals in the graph C*-algebras (`arXiv:2612.08677`)

- **Cycle:** `#3240` | **Contrib:** `#25495` | **Sweep:** `#28366`
- **Opportunity ID:** `OPP-2026-12-10-28271`
- **Domain:** `Operator Algebras (math.OA)`
- **Python Verifier (`-W error`):** [`verify_graph_calgebra_annihilators.py`](./verify_graph_calgebra_annihilators.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d68a8a42a7692da0d8e6bb11225c016cd0f9893c08ca49faa8e81a3291e59f9c`
- **Lean 4.36.0 Module:** [`GraphCalgebraAnnihilators.lean`](./GraphCalgebraAnnihilators.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies saturated hereditary vertex subsets and orthogonal ideal pair disjointness H cap H^perp == empty (prop2.6/lem3.4), annihilator support inclusion supp(U^perp) <= supp(U) (lem3.5), and regular ideal double-annihilator involution (H^perp)^perp == H.

- Verified 3 exact graph-algebra combinatorial suites confirming H cap H^perp disjointness, complement support monotonicity, and double-annihilator involution on cycle vertices {1, 4}
- Formalized 20 Init-only Lean 4.36.0 theorems including regular_ideal_double_annihilator, annihilator_disjoint_card, and gauge_invariant_projection_idem (ALL_ZERO_BAD)
