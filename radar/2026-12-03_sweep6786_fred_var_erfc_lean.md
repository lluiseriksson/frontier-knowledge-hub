# Sweep #6786 — Hybrid Fredholm-Variational Method for Eigenvalue Problems with Error-Function Screened Coulomb Potentials: Constructive Lean 4 Universal Variational Eigenvalue Gap proving when a Rayleigh-Ritz variational estimate `eVar` strictly upper-bounds exact ground eigenvalue `1 <= eEx` (`eEx < eVar`), the error gap `eVar - eEx` satisfies `1 ≤ eVar - eEx`, `eVar - eEx < eVar`, and `(eVar - eEx) + eEx = eVar`. (`arXiv:2611.38393`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Dimiter Prodanov ([arXiv:2611.38393](https://arxiv.org/abs/2611.38393))
- **Contribution:** `contributions/2026-12-04_fred-var-erfc-lean` (#6525)
- **Verification:** Python `0/0/0` (`e04dc2ba6b558ac5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Variational Eigenvalue Gap proving when a Rayleigh-Ritz variational estimate `eVar` strictly upper-bounds exact ground eigenvalue `1 <= eEx` (`eEx < eVar`), the error gap `eVar - eEx` satisfies `1 ≤ eVar - eEx`, `eVar - eEx < eVar`, and `(eVar - eEx) + eEx = eVar`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Hybrid Fredholm-Variational Rayleigh-Ritz Eigenvalue Upper-Bound Gap) (`0/0/0`):** exact arithmetic audit (`e04dc2ba6b558ac5`).
