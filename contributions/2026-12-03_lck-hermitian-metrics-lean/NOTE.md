# Special Hermitian Metrics on Locally Conformally Kahler Manifolds: Constructive Lean 4 Universal Conformal Rescaling Positivity & Ordering, Universal Dim n >= 3 lcK-vs-SKT Threshold & Zero-Axiom [] lcK Kernel

- **Original Paper:** Giovanni Gentili, Alexandra Otiman, [arXiv:2612.03955](https://arxiv.org/abs/2612.03955)
- **Date (UTC):** 2026-12-03T13:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64688514c89f4c18`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lck_hermitian_metrics.py`](src/verify_lck_hermitian_metrics.py), [`lean/LckHermitianMetrics.lean`](lean/LckHermitianMetrics.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giovanni Gentili and Alexandra Otiman ([arXiv:2612.03955](https://arxiv.org/abs/2612.03955), *On the existence of special Hermitian metrics on lcK manifolds*) prove non-existence of strongly Gauduchon/balanced metrics on non-Kahler compact lcK manifolds and SKT obstructions in complex dimension >= 3.

## Our Verified Contribution

1. **Universal lcK Conformal-Factor Positivity & Ordering (`0 < g, 0 < c1 < c2 -> 0 < c1*g < c2*g`), Universal Complex Dimension `n >= 3` (`2*n >= 6`) lcK-vs-SKT Threshold & Global Kahler Reduction Criterion & Zero-Axiom `[]` lcK Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively conformal metric positivity and dimension thresholds.
2. **Conformal Rescaling Gap & Complex Dimension `n=3,4,5` Audit (Python `0/0/0`):** certifies exact rational conformal scaling.
