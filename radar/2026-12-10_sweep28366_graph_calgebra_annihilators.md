# Sweep #28366 — Annihilators and regular ideals in the graph C*-algebras (`arXiv:2612.08677`, Cycle #3240)

- **Date:** 2026-12-10
- **Paper:** *Annihilators and regular ideals in the graph C*-algebras*, `arXiv:2612.08677` (`Operator Algebras (math.OA)`)
- **Contribution:** [#25495 — `contributions/2026-12-10_graph_calgebra_annihilators/NOTE.md`](../contributions/2026-12-10_graph_calgebra_annihilators/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28271` | **Verifier SHA-256:** `d68a8a42a7692da0d8e6bb11225c016cd0f9893c08ca49faa8e81a3291e59f9c`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_calgebra_annihilators.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphCalgebraAnnihilators.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact graph-algebra combinatorial suites confirming H cap H^perp disjointness, complement support monotonicity, and double-annihilator involution on cycle vertices {1, 4}
- Formalized 20 Init-only Lean 4.36.0 theorems including regular_ideal_double_annihilator, annihilator_disjoint_card, and gauge_invariant_projection_idem (ALL_ZERO_BAD)
