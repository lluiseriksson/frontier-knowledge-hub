# The Height Function Bisection Theorem for Convex Tetrahedra (`arXiv:2612.10770`)

- **Cycle:** `#2432` | **Contrib:** `#20558` | **Sweep:** `#22664`
- **Opportunity ID:** `OPP-2026-12-09-22254`
- **Domain:** `Convex Tetrahedron Height Bisection & Dihedral Angles (math.MG, math.CO)`
- **Python Verifier (`-W error`):** [`verify_tetrahedron_dihedral_height.py`](./verify_tetrahedron_dihedral_height.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=25f944def418d6e6b3f7f5c55926d9a03a19d6ac3a8cdbca782c9d8b2cf4b2ee`
- **Lean 4.36.0 Module:** [`lean/TetrahedronDihedralHeight.lean`](./lean/TetrahedronDihedralHeight.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal dihedral projection <perp(d), h> = 0, exact cross-product reduction, and obtuse-angle opposite-orientation criterion.

- Verified 3 exact-Q dihedral normal orthogonality, Pythagorean projection identity, and planar cross reduction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including proj_orthogonal_to_edge, proj_inner_eq_norm_cross, and proj_obtuse_of_opposite_cross (ALL_ZERO_BAD)
