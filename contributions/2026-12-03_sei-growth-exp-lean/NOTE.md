# A protocol for determining SEI growth exponents, and a falsification test for anomalous transport: Constructive Lean 4 Universal Fickian-falsification criterion proving for scaled growth exponent `a : Int` (where `a = 50` represents `t^(1/2)`), the parabolic deviation `2 * a - 100` vanishes IFF transport is exact Fickian diffusion (`a = 50`)

- **Original Paper:** Conrard Giresse Tetsassi Feugmo, [arXiv:2612.01923](https://arxiv.org/abs/2612.01923)
- **Date (UTC):** 2026-12-04T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab11d869dd032ebf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sei_growth_exp.py`](src/verify_sei_growth_exp.py), [`lean/SeiGrowthExp.lean`](lean/SeiGrowthExp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Conrard Giresse Tetsassi Feugmo ([arXiv:2612.01923](https://arxiv.org/abs/2612.01923), *A protocol for determining SEI growth exponents, and a falsification test for anomalous transport*) study A protocol for determining SEI growth exponents, and a falsification test for anomalous transport.

## Our Verified Contribution

1. **Universal Fickian-falsification criterion proving for scaled growth exponent `a : Int` (where `a = 50` represents `t^(1/2)`), the parabolic deviation `2 * a - 100` vanishes IFF transport is exact Fickian diffusion (`a = 50`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Battery SEI Growth-Exponent Parabolic-Diffusion Falsification Equivalence) (Python `0/0/0`, `ab11d869dd032ebf`):** exact-Q/integer verification.
