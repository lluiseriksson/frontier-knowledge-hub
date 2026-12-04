# A convergent Galerkin--Newton method for numerical bilinear Schrödinger control: Constructive Lean 4 Universal Two-Step Contractive Residual Decay Bound proving half-factor contraction `2 * e1 <= e0` and `2 * e2 <= e1` implies quarter-factor decay `4 * e2 <= e0`

- **Original Paper:** Roberto de A. Capistrano Filho, Pitágoras P. de Carvalho, Jefferson Herriques Bezerra, [arXiv:2612.00537](https://arxiv.org/abs/2612.00537)
- **Date (UTC):** 2026-12-04T12:06:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11caf6292b9b5ecd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_galerkin_newton_schrod.py`](src/verify_galerkin_newton_schrod.py), [`lean/GalerkinNewtonSchrod.lean`](lean/GalerkinNewtonSchrod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roberto de A. Capistrano Filho, Pitágoras P. de Carvalho, Jefferson Herriques Bezerra ([arXiv:2612.00537](https://arxiv.org/abs/2612.00537), *A convergent Galerkin--Newton method for numerical bilinear Schrödinger control*) study A convergent Galerkin--Newton method for numerical bilinear Schrödinger control.

## Our Verified Contribution

1. **Universal Two-Step Contractive Residual Decay Bound proving half-factor contraction `2 * e1 <= e0` and `2 * e2 <= e1` implies quarter-factor decay `4 * e2 <= e0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Galerkin-Newton Bilinear Schrodinger Contractive Residual Decay) (Python `0/0/0`, `11caf6292b9b5ecd`):** exact-Q/integer verification.
