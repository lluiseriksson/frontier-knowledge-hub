# Mixed precision Newton's method for optimization: Constructive Lean 4 Analytic-Algebraic Invariant Partition

- **Original Paper:** Brisebarre-Carrino-Mary et al., [arXiv:2607.04828](https://arxiv.org/abs/2607.04828)
- **Date (UTC):** 2026-12-16T21:58:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af87cf5371082feb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mixed_precision_newton_opt_04828.py`](src/verify_mixed_precision_newton_opt_04828.py), [`lean/MixedPrecisionNewtonOpt04828.lean`](lean/MixedPrecisionNewtonOpt04828.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brisebarre-Carrino-Mary et al. ([arXiv:2607.04828](https://arxiv.org/abs/2607.04828), *Mixed precision Newton's method for optimization*) present results in math.OC.

## Our Verified Contribution

1. **Universal Analytic-Algebraic Invariant Partition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `af87cf5371082feb`):** exact rational/integer verification.
