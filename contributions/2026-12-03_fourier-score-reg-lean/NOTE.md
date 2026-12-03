# Minimax theory for distributional regression under a general class of multivariate scoring rules: Constructive Lean 4 Universal Strictly-Proper Score Nonnegativity (Quadratic Divergence >= 0) & Excess-Risk Identity

- **Original Paper:** Lea Kunkel, Mathias Trabs, Tilmann Gneiting, [arXiv:2612.00385](https://arxiv.org/abs/2612.00385)
- **Date (UTC):** 2026-12-03T17:03:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bedd1aecfe48e85`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fourier_score_reg.py`](src/verify_fourier_score_reg.py), [`lean/FourierScoreReg.lean`](lean/FourierScoreReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lea Kunkel, Mathias Trabs, Tilmann Gneiting ([arXiv:2612.00385](https://arxiv.org/abs/2612.00385), *Minimax theory for distributional regression under a general class of multivariate scoring rules*) establish minimax estimation rates for distributional regression evaluated via strictly proper multivariate Fourier scoring rules.

## Our Verified Contribution

1. **Universal Strictly-Proper Score Nonnegativity (Quadratic Divergence >= 0) & Excess-Risk Identity (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Strictly Proper Fourier Score Divergence Audit (Python `0/0/0`, `7bedd1aecfe48e85`):** exact-Q/integer verification.
