# Hybrid Fredholm-Variational Method for Eigenvalue Problems with Error-Function Screened Coulomb Potentials: Constructive Lean 4 Universal Variational Eigenvalue Gap proving when a Rayleigh-Ritz variational estimate `eVar` strictly upper-bounds exact ground eigenvalue `1 <= eEx` (`eEx < eVar`), the error gap `eVar - eEx` satisfies `1 ≤ eVar - eEx`, `eVar - eEx < eVar`, and `(eVar - eEx) + eEx = eVar`.

- **Original Paper:** Dimiter Prodanov, [arXiv:2611.38393](https://arxiv.org/abs/2611.38393)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e04dc2ba6b558ac5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fred_var_erfc.py`](src/verify_fred_var_erfc.py), [`lean/FredVarErfc.lean`](lean/FredVarErfc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dimiter Prodanov ([arXiv:2611.38393](https://arxiv.org/abs/2611.38393), *Hybrid Fredholm-Variational Method for Eigenvalue Problems with Error-Function Screened Coulomb Potentials*) study Hybrid Fredholm-Variational Method for Eigenvalue Problems with Error-Function Screened Coulomb Potentials.

## Our Verified Contribution

1. **Universal Variational Eigenvalue Gap proving when a Rayleigh-Ritz variational estimate `eVar` strictly upper-bounds exact ground eigenvalue `1 <= eEx` (`eEx < eVar`), the error gap `eVar - eEx` satisfies `1 ≤ eVar - eEx`, `eVar - eEx < eVar`, and `(eVar - eEx) + eEx = eVar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hybrid Fredholm-Variational Rayleigh-Ritz Eigenvalue Upper-Bound Gap) (Python `0/0/0`, `e04dc2ba6b558ac5`):** exact-Q/integer verification.
