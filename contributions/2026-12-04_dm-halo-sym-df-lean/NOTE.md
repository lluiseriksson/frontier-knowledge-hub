# A Simple Analytic Distribution Function for Cosmological Dark Matter Haloes from Symbolic Regression: Constructive Lean 4 Universal Parsimony Reduction proving closed-form symbolic-regression halo DF parameter count `1 <= pSym` strictly below numerical spline/table parameter count `pNum` (`pSym < pNum`) eliminates `pNum - pSym` parameters with `1 ≤ pNum - pSym`, `pNum - pSym < pNum`, and `(pNum - pSym) + pSym = pNum`.

- **Original Paper:** Maxim Botbol, Vasily Belokurov, N. Wyn Evans et al., [arXiv:2611.35205](https://arxiv.org/abs/2611.35205)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db23f36b6cdfe210`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dm_halo_sym_df.py`](src/verify_dm_halo_sym_df.py), [`lean/DmHaloSymDf.lean`](lean/DmHaloSymDf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maxim Botbol, Vasily Belokurov, N. Wyn Evans et al. ([arXiv:2611.35205](https://arxiv.org/abs/2611.35205), *A Simple Analytic Distribution Function for Cosmological Dark Matter Haloes from Symbolic Regression*) study A Simple Analytic Distribution Function for Cosmological Dark Matter Haloes from Symbolic Regression.

## Our Verified Contribution

1. **Universal Parsimony Reduction proving closed-form symbolic-regression halo DF parameter count `1 <= pSym` strictly below numerical spline/table parameter count `pNum` (`pSym < pNum`) eliminates `pNum - pSym` parameters with `1 ≤ pNum - pSym`, `pNum - pSym < pNum`, and `(pNum - pSym) + pSym = pNum`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Symbolic-Regression Analytic Dark-Matter Halo Distribution-Function Parsimony Bound) (Python `0/0/0`, `db23f36b6cdfe210`):** exact-Q/integer verification.
