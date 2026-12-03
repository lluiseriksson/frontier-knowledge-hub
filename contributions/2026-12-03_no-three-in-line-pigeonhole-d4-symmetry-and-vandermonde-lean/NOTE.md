# No-Three-in-Line Problem on the n x n Grid: Constructive Lean 4 Pigeonhole 2n Upper Bound, Dihedral D_4 Determinant Invariance & Modular Parabola Vandermonde Factorization

- **Original Paper:** Dmitry Kamenetsky, [arXiv:2612.02903](https://arxiv.org/abs/2612.02903)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f42606e7ff92ce6`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_no_three_in_line_grid.py`](src/verify_no_three_in_line_grid.py), [`lean/NoThreeInLineGrid.lean`](lean/NoThreeInLineGrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dmitry Kamenetsky ([arXiv:2612.02903](https://arxiv.org/abs/2612.02903), *A super-polylogarithmic excess in the no-three-in-line problem*) improves upon the 1975 Hall-Jackson-Sudbery-Wild `(3/2 - o(1))n` construction on the `n x n` integer grid by building a square ring and applying symmetric group flips to achieve a super-polylogarithmic excess above `3n/2`.

## Our Verified Contribution

1. **Pigeonhole `2n` Upper Bound, `D_4` Symmetry Invariance & Parabola Vandermonde Factorization (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact pigeonhole upper bound: if each of the `n` rows contains at most `2` points, total size `<= 2*n`; (b) exact collinearity-determinant invariance under arbitrary translations, `90`-degree rotation `(x, y) -> (-y, x)`, and exact negation under reflection `(x, y) -> (y, x)` (certifying full `D_4` dihedral symmetry!); and (c) exact parabola Vandermonde factorization `orient2((x1, x1^2), (x2, x2^2), (x3, x3^2)) = (x2-x1)(x3-x1)(x3-x2)` (certifying Erdos's modular parabola construction over `F_p`).
2. **Exact Optimal `2n` Grid & Erdos Modular-Parabola Audit (Python `0/0/0`):** Machine-constructs and exhaustively verifies optimal `2n` no-three-in-line grids for `n = 2..6` across all `8` `D_4` symmetries plus `506` Vandermonde triples over `F_p` (`p in {3,5,7,11,13}`).
