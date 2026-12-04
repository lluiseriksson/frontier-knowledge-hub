# Spectral Components Require Distinct Coefficients: Constructive Lean 4 Universal Distinct-Coefficient Spectral Excess proving assigning distinct weights `c1 > c2` to active band `s1 >= 1` strictly separates the weighted spectrum from shared coefficient `c2 * (s1 + s2)` by exact excess `(c1 - c2) * s1`

- **Original Paper:** Sunho Lee, Pureum Kim, Hae Beom Lee, Kyong Hwan Jin, [arXiv:2612.05565](https://arxiv.org/abs/2612.05565)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0037830f9bfcd9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spec_comp_coeff.py`](src/verify_spec_comp_coeff.py), [`lean/SpecCompCoeff.lean`](lean/SpecCompCoeff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sunho Lee, Pureum Kim, Hae Beom Lee, Kyong Hwan Jin ([arXiv:2612.05565](https://arxiv.org/abs/2612.05565), *Spectral Components Require Distinct Coefficients*) study Spectral Components Require Distinct Coefficients.

## Our Verified Contribution

1. **Universal Distinct-Coefficient Spectral Excess proving assigning distinct weights `c1 > c2` to active band `s1 >= 1` strictly separates the weighted spectrum from shared coefficient `c2 * (s1 + s2)` by exact excess `(c1 - c2) * s1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distinct Spectral-Component Coefficient Separation Identity) (Python `0/0/0`, `d0037830f9bfcd9a`):** exact-Q/integer verification.
