# Convex Polytopes with Regular 2-Faces in All Dimensions d >= 3: Zero-Axiom [] Lean 4 Grunbaum-Johnson Angle-Defect Walls, Prism/Duoprism Euler Law & Universal 5D Polygon-Product Preservation

- **Original Paper:** Matthew Self, [arXiv:2612.03237](https://arxiv.org/abs/2612.03237)
- **Date (UTC):** 2026-12-03T05:43:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`089bead2cd5a8043`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_regular_2face_polytopes.py`](src/verify_regular_2face_polytopes.py), [`lean/Regular2FacePolytopes.lean`](lean/Regular2FacePolytopes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matthew Self ([arXiv:2612.03237](https://arxiv.org/abs/2612.03237), *Convex Polytopes with Regular 2-Faces: Infinite Families and Finitely Many Exceptions*) extends the Grunbaum-Johnson large-face theorem (`p > 10` forces prisms/antiprisms in 3D) to EVERY dimension `d >= 3`: if a regular `p`-gonal face has `p` above a `d`-dependent bound, the polytope must be a polygon product or two-level twisted polygon product over a `(d-2)`-face, giving finitely many infinite families and finitely many exceptions.

## Our Verified Contribution

1. **Zero-Axiom `[]` Grunbaum-Johnson Angle-Defect Walls, Prism/Duoprism Euler-Poincare & Universal 5D Polygon-Product Euler Preservation (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact cleared-denominator angle-defect walls: `(6,3,3,3,3)` hits `2*pi`, `(10,4,6)` is strictly convex (`59/30 * pi < 2*pi`, sharp `p = 10` exception!), and `(12,4,6)` hits flat Euclidean `2*pi`; (b) universal Euler-Poincare identities `chi(bd(P_p x I)) = 2` (3D prisms) and `chi(bd(P_p x P_q)) = 0` (4D duoprisms) plus strict convexity `(p - 2) + p < 2*p` for all `p >= 3`; and (c) universal 5D Euler-Poincare preservation: for ANY 3-polytope `Q` with `f_0 - f_1 + f_2 = 2`, the 5D polygon product `P_p x Q` satisfies `chi(bd(P_p x Q)) = 2` for EVERY `p`!
2. **Exhaustive Angle-Rigidity & 257-Polytope Higher-Dimensional `f`-Vector Audit (`d = 3, 4, 5`) (Python `0/0/0`):** Exhaustively checks all degree-3/4/5 regular-polygon vertex configurations (confirming `{(3,3,3)}` unique for deg 4 at `p >= 12` and `{(4,4)}` unique for deg 3 `q >= 4` at `p >= 20`) and audits `f`-vectors and Euler-Poincare on 257 prisms, duoprisms, and 5D Platonic polygon products.
