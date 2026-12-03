# Borsuk Number of Shadow Boundaries: 100% Zero-Axiom Lean 4 Proofs of Tetrahedron bn(V(T))=4, Midpoint-Edge Exception Supporting Planes & Face-Normal Centroid Interior

- **Original Paper:** Gyivan Lopez-Campos & Déborah Oliveros, [arXiv:2612.00866](https://arxiv.org/abs/2612.00866)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4c7c5505f577983`), Lean 4.36.0 `4/4` (**4/4 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_borsuk_shadow_boundaries.py`](src/verify_borsuk_shadow_boundaries.py), [`lean/BorsukShadowBoundaries.lean`](lean/BorsukShadowBoundaries.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gyivan Lopez-Campos and Déborah Oliveros ([arXiv:2612.00866](https://arxiv.org/abs/2612.00866), *On the Borsuk number of shadow boundaries*) prove (`Theorem Thm:Main`) that for a constant-width body `S in R^3` (smooth, of revolution, or contained in a Reuleaux polyhedron), `bn(S∂(S, u)) = 3` for all `u in S^2`, EXCEPT when `S` contains the vertices of the regular unit tetrahedron `T` and `u` is a midpoint-edge direction (where `bn(S∂(S, u)) = 4`), using `Lemma:Boundary`.

## Our Verified Contribution

1. **100% Zero-Axiom (`4/4 []`) Regular Tetrahedron Borsuk Geometry & Midpoint-Edge Exception (Lean 4):** Over `V(T) = {(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)} subset Z^3`, proves with **ZERO axioms (`[]`)**: (a) all 6 pairwise squared distances equal `8` AND EVERY 3-coloring `c : TetV -> Color3` has a monochromatic diameter pair (`bn(V(T)) = 4`); (b) for ALL 3 midpoint-edge directions `{(1,0,0), (0,1,0), (0,0,1)}`, EVERY vertex admits an explicit orthogonal supporting normal `w perp u` strictly separating it from the other 3 vertices (`V(T) subset S∂(T, u) => bn = 4`); (c) for ALL 4 face-normal directions `u in V(T)`, `proj_u(u)` is the exact centroid `(1/3, 1/3, 1/3)` of the other 3 projected vertices; AND (d) general `Lemma:Boundary` Borsuk-cover monotonicity!
2. **Exhaustive 3-Coloring & 124-Direction Exact Shadow-Boundary Audit (Python `0/0/0`):** Audits all `3^4 = 81` 3-colorings, all 3 midpoint-edge & 4 face-normal exact rational projections, and all `124` nonzero grid directions in `[-2, 2]^3` (`84` quadrilateral vs `40` triangular shadows).
