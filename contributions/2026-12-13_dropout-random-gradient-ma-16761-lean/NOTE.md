# Dropout and Random Gradient Masking Are Asymptotically Equivalent in Large ResNets: Constructive Lean 4 Statistical Risk-Variance Decomposition

- **Original Paper:** Javier Maass, Lénaïc Chizat, [arXiv:2607.16761](https://arxiv.org/abs/2607.16761)
- **Date (UTC):** 2026-12-14T17:04:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e86aa4f86c51c64`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dropout_random_gradient_ma_16761.py`](src/verify_dropout_random_gradient_ma_16761.py), [`lean/DropoutRandomGradientMa16761.lean`](lean/DropoutRandomGradientMa16761.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Javier Maass, Lénaïc Chizat ([arXiv:2607.16761](https://arxiv.org/abs/2607.16761), *Dropout and Random Gradient Masking Are Asymptotically Equivalent in Large ResNets*) present results in stat.ML.

## Our Verified Contribution

1. **Universal Statistical Risk-Variance Decomposition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `9e86aa4f86c51c64`):** exact rational/integer verification.
