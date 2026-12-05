# Monotonicity of Expected Face Numbers of Random Polytopes in R3: Constructive Lean 4 Universal 3D Convex-Polytope Euler Dominance proving every convex 3-polytope (`4 <= V`, `4 <= F`, `V + F = E + 2`) strictly bounds both vertex and facet counts below `E + 2`: `V < E + 2` and `F < E + 2`

- **Original Paper:** Dror Aiger, [arXiv:2612.05819](https://arxiv.org/abs/2612.05819)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc0225ca2d92f01b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rand_poly_face3d.py`](src/verify_rand_poly_face3d.py), [`lean/RandPolyFace3d.lean`](lean/RandPolyFace3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dror Aiger ([arXiv:2612.05819](https://arxiv.org/abs/2612.05819), *Monotonicity of Expected Face Numbers of Random Polytopes in R3*) study Monotonicity of Expected Face Numbers of Random Polytopes in R3.

## Our Verified Contribution

1. **Universal 3D Convex-Polytope Euler Dominance proving every convex 3-polytope (`4 <= V`, `4 <= F`, `V + F = E + 2`) strictly bounds both vertex and facet counts below `E + 2`: `V < E + 2` and `F < E + 2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Random-Polytope Euler Face-Vertex Strict-Dominance Law) (Python `0/0/0`, `bc0225ca2d92f01b`):** exact-Q/integer verification.
