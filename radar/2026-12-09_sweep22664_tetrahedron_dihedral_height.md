# Sweep #22664 — The Height Function Bisection Theorem for Convex Tetrahedra (`arXiv:2612.10770`, Cycle #2432)

- **Date:** 2026-12-09
- **Paper:** *The Height Function Bisection Theorem for Convex Tetrahedra*, `arXiv:2612.10770` (`Convex Tetrahedron Height Bisection & Dihedral Angles (math.MG, math.CO)`)
- **Contribution:** [#20558 — `contributions/2026-12-09_tetrahedron_dihedral_height/NOTE.md`](../contributions/2026-12-09_tetrahedron_dihedral_height/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22254` | **Verifier SHA-256:** `25f944def418d6e6b3f7f5c55926d9a03a19d6ac3a8cdbca782c9d8b2cf4b2ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_tetrahedron_dihedral_height.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TetrahedronDihedralHeight.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dihedral normal orthogonality, Pythagorean projection identity, and planar cross reduction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including proj_orthogonal_to_edge, proj_inner_eq_norm_cross, and proj_obtuse_of_opposite_cross (ALL_ZERO_BAD)
