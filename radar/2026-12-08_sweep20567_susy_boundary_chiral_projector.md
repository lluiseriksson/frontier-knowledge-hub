# Sweep #20567 — N=2 supersymmetry on manifolds with boundary: Projectors and chiral density formulae (`arXiv:2612.11501`, Cycle #2115)

- **Date:** 2026-12-08
- **Paper:** *N=2 supersymmetry on manifolds with boundary: Projectors and chiral density formulae*, `arXiv:2612.11501` (`Supersymmetry Boundary Projectors & Clifford Algebra (hep-th)`)
- **Contribution:** [#18781 — `contributions/2026-12-08_susy_boundary_chiral_projector/NOTE.md`](../contributions/2026-12-08_susy_boundary_chiral_projector/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20597` | **Verifier SHA-256:** `74549be9d2f0b95d199fbf693e48d076bd06f6064509c131afaed72e12d5f67a`
- **Verification:** **CLEAN PASS** — `python -W error verify_susy_boundary_chiral_projector.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SusyBoundaryChiralProjector.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Clifford matrix projector algebras in 2D and 4D confirming unit partition, idempotence, and half-trace
- Formalized 20 Init-only Lean 4.36.0 theorems including proj_sum_eq_two, proj_ortho_when_involution, and proj_plus_idem (ALL_ZERO_BAD)
