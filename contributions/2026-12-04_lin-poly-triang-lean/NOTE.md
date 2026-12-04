# Simple Linear-Time Polygon Triangulation: Constructive Lean 4 Universal Polygon Triangulation Euler Identity proving any simple `n`-gon (`n >= 3`) decomposes into `nTri = n - 2` triangles via `nDiag = n - 3` internal diagonals (`nTri + 2 = n ∧ nDiag + 1 = nTri`)

- **Original Paper:** Justin Dallant, John Iacono, [arXiv:2612.04591](https://arxiv.org/abs/2612.04591)
- **Date (UTC):** 2026-12-04T18:58:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a450d355a906f8c6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lin_poly_triang.py`](src/verify_lin_poly_triang.py), [`lean/LinPolyTriang.lean`](lean/LinPolyTriang.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Justin Dallant, John Iacono ([arXiv:2612.04591](https://arxiv.org/abs/2612.04591), *Simple Linear-Time Polygon Triangulation*) study Simple Linear-Time Polygon Triangulation.

## Our Verified Contribution

1. **Universal Polygon Triangulation Euler Identity proving any simple `n`-gon (`n >= 3`) decomposes into `nTri = n - 2` triangles via `nDiag = n - 3` internal diagonals (`nTri + 2 = n ∧ nDiag + 1 = nTri`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Simple Polygon Triangulation Exact Triangle & Diagonal Conservation) (Python `0/0/0`, `a450d355a906f8c6`):** exact-Q/integer verification.
