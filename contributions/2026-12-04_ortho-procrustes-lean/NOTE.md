# Uncertainty Quantification of Least Squares Estimator for Generalized Orthogonal Procrustes Problems: Constructive Lean 4 Universal `O(2)` Procrustes norm-preservation identity proving both `90`-degree rotation `(x, y) -> (-y, x)` and axis reflection `(x, y) -> (-x, y)` preserve squared Euclidean norm `x * x + y * y` identically on `Int`

- **Original Paper:** Shenghan Luo, [arXiv:2612.00054](https://arxiv.org/abs/2612.00054)
- **Date (UTC):** 2026-12-04T07:17:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d40f5f589f7aeae1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ortho_procrustes.py`](src/verify_ortho_procrustes.py), [`lean/OrthoProcrustes.lean`](lean/OrthoProcrustes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shenghan Luo ([arXiv:2612.00054](https://arxiv.org/abs/2612.00054), *Uncertainty Quantification of Least Squares Estimator for Generalized Orthogonal Procrustes Problems*) study Uncertainty Quantification of Least Squares Estimator for Generalized Orthogonal Procrustes Problems.

## Our Verified Contribution

1. **Universal `O(2)` Procrustes norm-preservation identity proving both `90`-degree rotation `(x, y) -> (-y, x)` and axis reflection `(x, y) -> (-x, y)` preserve squared Euclidean norm `x * x + y * y` identically on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generalized Orthogonal-Procrustes Exact Isometry Norm-Invariance Law) (Python `0/0/0`, `d40f5f589f7aeae1`):** exact-Q/integer verification.
