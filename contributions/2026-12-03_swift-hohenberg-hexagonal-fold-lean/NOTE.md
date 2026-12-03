# Localized Hexagonal Patches in the Planar Swift-Hohenberg Equation (nu = 8/5): Constructive Lean 4 Universal Hexagonal Saddle-Node Fold Completing-the-Square, Eisenstein Resonant Triad & Zero-Axiom [] nu=8/5 Fold Kernel

- **Original Paper:** Katherine Xie, Jie Wu, Xiaohui Xie, [arXiv:2612.04282](https://arxiv.org/abs/2612.04282)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac36d17e5bd3090e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_swift_hohenberg_hexagonal_fold.py`](src/verify_swift_hohenberg_hexagonal_fold.py), [`lean/SwiftHohenbergHexagonalFold.lean`](lean/SwiftHohenbergHexagonalFold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Katherine Xie, Jie Wu, and Xiaohui Xie ([arXiv:2612.04282](https://arxiv.org/abs/2612.04282), *Growth and coexistence of localized hexagonal patches in the planar Swift-Hohenberg equation*) construct stationary localized hexagonal patch branches through two nondegenerate folds at quadratic coefficient `nu = 8/5`.

## Our Verified Contribution

1. **Universal Hexagonal Amplitude Completing-the-Square Identity `15*(15 A^2 - 2 nu A + mu) = (15 A - nu)^2 + (15 mu - nu^2)` (Exact Fold `mu_hex = nu^2/15`), Universal Eisenstein Resonant Hexagonal Triad (`k1+k2+k3 = 0`, `|k_j|^2 = a^2`) & Zero-Axiom `[]` `nu = 8/5` Fold Kernel (`mu_hex = 64/375 < mu_1d = 16/25`) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact subcritical hexagonal fold geometry.
2. **Exact-`Q` `nu = 8/5` Stationary/Derivative Fold Audit & Eisenstein Hexagonal Triad Dot-Product (`-1/2`) Audit (Python `0/0/0`):** certifies exact resonant closure and symbol annihilation.
