# Model-Independent Reconstruction of the Proton-Proton Source Function via Regularized Inversion: Constructive Lean 4 Universal Tikhonov spectral filter monotonicity proving `s2 / (s2 + lam) < 1` and increasing regularization `lam1 <= lam2` monotonically damps high-frequency modes (`s2*(s2+lam1) <= s2*(s2+lam2)`)

- **Original Paper:** Ao-Sheng Xiong, Qi-Wei Yuan, Duo-Lun Ge, Ming-Zhu Liu, Fu-Sheng Yu, Zhi-Wei Liu, [arXiv:2612.03280](https://arxiv.org/abs/2612.03280)
- **Date (UTC):** 2026-12-04T02:34:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fff7abed9d0aa978`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_femto_tikhonov_inv.py`](src/verify_femto_tikhonov_inv.py), [`lean/FemtoTikhonovInv.lean`](lean/FemtoTikhonovInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ao-Sheng Xiong, Qi-Wei Yuan, Duo-Lun Ge, Ming-Zhu Liu, Fu-Sheng Yu, Zhi-Wei Liu ([arXiv:2612.03280](https://arxiv.org/abs/2612.03280), *Model-Independent Reconstruction of the Proton-Proton Source Function via Regularized Inversion*) study Model-Independent Reconstruction of the Proton-Proton Source Function via Regularized Inversion.

## Our Verified Contribution

1. **Universal Tikhonov spectral filter monotonicity proving `s2 / (s2 + lam) < 1` and increasing regularization `lam1 <= lam2` monotonically damps high-frequency modes (`s2*(s2+lam1) <= s2*(s2+lam2)`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Femtoscopy Source Regularized Tikhonov Filter Monotonicity) (Python `0/0/0`, `fff7abed9d0aa978`):** exact-Q/integer verification.
