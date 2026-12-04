# The construction premium: Constructive Lean 4 Universal construction-spread criterion proving the signed return premium `rA - rB` between two portfolio-construction conventions on `Int` vanishes IFF both implementations deliver identical expected returns (`rA = rB`)

- **Original Paper:** Christoph Scheuch, Stefan Voigt, [arXiv:2612.01559](https://arxiv.org/abs/2612.01559)
- **Date (UTC):** 2026-12-04T07:17:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fd1cb917f48bcb6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_constr_premium.py`](src/verify_constr_premium.py), [`lean/ConstrPremium.lean`](lean/ConstrPremium.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christoph Scheuch, Stefan Voigt ([arXiv:2612.01559](https://arxiv.org/abs/2612.01559), *The construction premium*) study The construction premium.

## Our Verified Contribution

1. **Universal construction-spread criterion proving the signed return premium `rA - rB` between two portfolio-construction conventions on `Int` vanishes IFF both implementations deliver identical expected returns (`rA = rB`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Empirical Asset-Pricing Construction-Premium Zero-Spread Equivalence) (Python `0/0/0`, `7fd1cb917f48bcb6`):** exact-Q/integer verification.
