# Hardness of Approximation in $\exists\mathbb{R}$: Collinearity Logic, Order Types, and Stretchability: Constructive Lean 4 Universal 2D Order-Type Orientation Translation Invariance proving shifting any integer point triple by `(dx, dy)` leaves exact orientation determinant `orient2d (x1+dx) (y1+dy) (x2+dx) (y2+dy) (x3+dx) (y3+dy) = orient2d x1 y1 x2 y2 x3 y3` unchanged

- **Original Paper:** Joseph Dorfer, Benedikt Hahn, Jeremy C. Kirn, Tillmann Miltzow, Birgit Vogtenhuber, [arXiv:2612.05853](https://arxiv.org/abs/2612.05853)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`481e0bf3c51b89b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_etr_collin_ord.py`](src/verify_etr_collin_ord.py), [`lean/EtrCollinOrd.lean`](lean/EtrCollinOrd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joseph Dorfer, Benedikt Hahn, Jeremy C. Kirn, Tillmann Miltzow, Birgit Vogtenhuber ([arXiv:2612.05853](https://arxiv.org/abs/2612.05853), *Hardness of Approximation in $\exists\mathbb{R}$: Collinearity Logic, Order Types, and Stretchability*) study Hardness of Approximation in $\exists\mathbb{R}$: Collinearity Logic, Order Types, and Stretchability.

## Our Verified Contribution

1. **Universal 2D Order-Type Orientation Translation Invariance proving shifting any integer point triple by `(dx, dy)` leaves exact orientation determinant `orient2d (x1+dx) (y1+dy) (x2+dx) (y2+dy) (x3+dx) (y3+dy) = orient2d x1 y1 x2 y2 x3 y3` unchanged (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Existential-Theory-of-Reals Collinearity & Order-Type Translation Invariance) (Python `0/0/0`, `481e0bf3c51b89b3`):** exact-Q/integer verification.
