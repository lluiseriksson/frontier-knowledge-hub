# N=2 supersymmetry on manifolds with boundary: Projectors and chiral density formulae (`arXiv:2612.11501`)

- **Cycle:** `#2115` | **Contrib:** `#18781` | **Sweep:** `#20567`
- **Opportunity ID:** `OPP-2026-12-08-20597`
- **Domain:** `Supersymmetry Boundary Projectors & Clifford Algebra (hep-th)`
- **Python Verifier (`-W error`):** [`verify_susy_boundary_chiral_projector.py`](./verify_susy_boundary_chiral_projector.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=74549be9d2f0b95d199fbf693e48d076bd06f6064509c131afaed72e12d5f67a`
- **Lean 4.36.0 Module:** [`lean/SusyBoundaryChiralProjector.lean`](./lean/SusyBoundaryChiralProjector.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal idempotence Pi_+ + Pi_- = I, Pi_+^2 = Pi_+, Pi_+ Pi_- = 0 for boundary Clifford involutions Gamma^2 = I.

- Verified 3 exact-Q Clifford matrix projector algebras in 2D and 4D confirming unit partition, idempotence, and half-trace
- Formalized 20 Init-only Lean 4.36.0 theorems including proj_sum_eq_two, proj_ortho_when_involution, and proj_plus_idem (ALL_ZERO_BAD)
