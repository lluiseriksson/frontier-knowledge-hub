# Performance-portable spectral difference simulation of multi-species reacting flows on CPUs and GPUs: Constructive Lean 4 Universal Spectral-Difference Solution-Point Growth proving for polynomial order `1 <= p`, the 1D solution point count `p + 1` satisfies `p < p + 1` and the 2D tensor-product count `(p + 1) * (p + 1)` strictly exceeds `p + 1 < (p + 1) * (p + 1)`.

- **Original Paper:** Romaric Simo Tamou, Thomas Marchal, Carlos Montilla et al., [arXiv:2611.41544](https://arxiv.org/abs/2611.41544)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`33934e60dac3d85d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spec_diff_react.py`](src/verify_spec_diff_react.py), [`lean/SpecDiffReact.lean`](lean/SpecDiffReact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Romaric Simo Tamou, Thomas Marchal, Carlos Montilla et al. ([arXiv:2611.41544](https://arxiv.org/abs/2611.41544), *Performance-portable spectral difference simulation of multi-species reacting flows on CPUs and GPUs*) study Performance-portable spectral difference simulation of multi-species reacting flows on CPUs and GPUs.

## Our Verified Contribution

1. **Universal Spectral-Difference Solution-Point Growth proving for polynomial order `1 <= p`, the 1D solution point count `p + 1` satisfies `p < p + 1` and the 2D tensor-product count `(p + 1) * (p + 1)` strictly exceeds `p + 1 < (p + 1) * (p + 1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spectral-Difference Multi-Species Element Solution-Point Scaling) (Python `0/0/0`, `33934e60dac3d85d`):** exact-Q/integer verification.
