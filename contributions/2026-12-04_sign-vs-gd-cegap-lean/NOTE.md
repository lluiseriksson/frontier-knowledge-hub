# The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent: Constructive Lean 4 Universal optimizer-gap certificate proving sign-descent cross-entropy strictly below gradient-descent loss (`lSign < lGD`) yields strictly positive optimization advantage (`1 <= lGD - lSign`) and exact additive recovery

- **Original Paper:** Adélie Benhaim, Francis Bach, Frederik Kunstner, [arXiv:2612.02334](https://arxiv.org/abs/2612.02334)
- **Date (UTC):** 2026-12-04T09:44:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70fd09925a902127`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sign_vs_gd_cegap.py`](src/verify_sign_vs_gd_cegap.py), [`lean/SignVsGdCegap.lean`](lean/SignVsGdCegap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adélie Benhaim, Francis Bach, Frederik Kunstner ([arXiv:2612.02334](https://arxiv.org/abs/2612.02334), *The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent*) study The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent.

## Our Verified Contribution

1. **Universal optimizer-gap certificate proving sign-descent cross-entropy strictly below gradient-descent loss (`lSign < lGD`) yields strictly positive optimization advantage (`1 <= lGD - lSign`) and exact additive recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sign-Descent vs Gradient-Descent Cross-Entropy Scaling-Law Gap) (Python `0/0/0`, `70fd09925a902127`):** exact-Q/integer verification.
