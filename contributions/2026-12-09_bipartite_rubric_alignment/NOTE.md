# NFL-World: A Multimodal World Model for Understanding American Football Plays (`arXiv:2612.10827`)

- **Cycle:** `#2402` | **Contrib:** `#20528` | **Sweep:** `#22634`
- **Opportunity ID:** `OPP-2026-12-09-22224`
- **Domain:** `Weighted Bipartite Rubric Alignment & Mirror Symmetry (cs.LG, cs.CV)`
- **Python Verifier (`-W error`):** [`verify_bipartite_rubric_alignment.py`](./verify_bipartite_rubric_alignment.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b38ae7f4811419f533f07b4ea4ab1cfe1509a27c0b002f1fb0f32f8d3008eded`
- **Lean 4.36.0 Module:** [`lean/BipartiteRubricAlignment.lean`](./lean/BipartiteRubricAlignment.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies symmetric bipartite rubric score A(q,c) <= 1, mirror-symmetry max invariance, and convex route-weight envelopes.

- Verified 3 exact-Q bipartite rubric upper bound, convex route token weights (0.55, 0.25, 0.20), and mirror symmetry checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pairScore2_le_weightCap, mirrorMax_comm, and routeCombo3_le_max (ALL_ZERO_BAD)
