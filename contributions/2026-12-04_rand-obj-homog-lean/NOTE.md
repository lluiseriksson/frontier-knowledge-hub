# Supervised Homogeneity Testing for Random Objects: Mean-Variance, Residual, and Angle-Based Geometric Methods: Constructive Lean 4 Universal Frechet ANOVA Split proving within-group variance `vW` plus between-group signal `vB` summing to total variance `vW + vB = vTot` yields `vW <= vTot` and vanishes (`vB = 0`, exact homogeneity) iff `vW = vTot`.

- **Original Paper:** Satarupa Bhattacharjee, Swarnali Raha, Dipankar Bandyopadhyay, [arXiv:2612.05062](https://arxiv.org/abs/2612.05062)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f548de5eb051b7d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rand_obj_homog.py`](src/verify_rand_obj_homog.py), [`lean/RandObjHomog.lean`](lean/RandObjHomog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Satarupa Bhattacharjee, Swarnali Raha, Dipankar Bandyopadhyay ([arXiv:2612.05062](https://arxiv.org/abs/2612.05062), *Supervised Homogeneity Testing for Random Objects: Mean-Variance, Residual, and Angle-Based Geometric Methods*) study Supervised Homogeneity Testing for Random Objects: Mean-Variance, Residual, and Angle-Based Geometric Methods.

## Our Verified Contribution

1. **Universal Frechet ANOVA Split proving within-group variance `vW` plus between-group signal `vB` summing to total variance `vW + vB = vTot` yields `vW <= vTot` and vanishes (`vB = 0`, exact homogeneity) iff `vW = vTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Metric-Space Random-Object Within-Plus-Between Frechet Variance Decomposition) (Python `0/0/0`, `f548de5eb051b7d2`):** exact-Q/integer verification.
