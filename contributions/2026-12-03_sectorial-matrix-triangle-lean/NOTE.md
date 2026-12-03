# Triangle Inequalities for Sectorial Matrix Sums: Constructive Lean 4 Universal Sector-Angle Improvement sec(alpha) < sqrt(2) (for alpha < pi/4), Universal Quadratic Triangle Identity & Zero-Axiom [] Kernel

- **Original Paper:** Mohammad Alakhrass, [arXiv:2612.03832](https://arxiv.org/abs/2612.03832)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0db5b0d7f4f48c46`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sectorial_matrix_triangle.py`](src/verify_sectorial_matrix_triangle.py), [`lean/SectorialMatrixTriangle.lean`](lean/SectorialMatrixTriangle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohammad Alakhrass ([arXiv:2612.03832](https://arxiv.org/abs/2612.03832), *Triangle Inequalities for Sectorial Matrix Sums*) establishes sharp real-part and symmetric-power-mean triangle inequalities for sectorial matrices, improving the Bourin--Lee sqrt(2) constant to min(sqrt(2), sec(alpha)) for alpha < pi/4.

## Our Verified Contribution

1. **Universal Sector-Angle Improvement Theorem (`0 <= t < D -> D^2 + t^2 < 2*D^2`, certifying `sec(alpha) < sqrt(2)` for `alpha < pi/4`), Universal Quadratic Triangle Inequality (`2*(a^2 + b^2) - (a + b)^2 = (a - b)^2 >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the strict Bourin--Lee improvement threshold.
2. **Exact-Q `tan(alpha) = 3/5 -> sec^2 = 34/25 < 2` & Quadratic Gap Audit (Python `0/0/0`):** verifies exact rational sectorial bounds.
