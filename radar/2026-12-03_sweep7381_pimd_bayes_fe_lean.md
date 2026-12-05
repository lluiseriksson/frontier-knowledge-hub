# Sweep #7381 — Bayesian reconstruction of quantum free energies from path-integral molecular dynamics: Constructive Lean 4 Universal Bayesian-PIMD Tightening proving Bayesian free-energy uncertainty `1 <= sBay` strictly below standard thermodynamic-integration uncertainty `sTi` (`sBay < sTi`) lowers estimation error by `sTi - sBay` with `1 ≤ sTi - sBay`, `sTi - sBay < sTi`, and `(sTi - sBay) + sBay = sTi`. (`arXiv:2611.36489`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Alexander V. Shapeev, Ivan S. Novikov, Ekaterina Spirande et al. ([arXiv:2611.36489](https://arxiv.org/abs/2611.36489))
- **Contribution:** `contributions/2026-12-04_pimd-bayes-fe-lean` (#7119)
- **Verification:** Python `0/0/0` (`6812f45a52a6965b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bayesian-PIMD Tightening proving Bayesian free-energy uncertainty `1 <= sBay` strictly below standard thermodynamic-integration uncertainty `sTi` (`sBay < sTi`) lowers estimation error by `sTi - sBay` with `1 ≤ sTi - sBay`, `sTi - sBay < sTi`, and `(sTi - sBay) + sBay = sTi`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Bayesian PIMD Quantum Free-Energy Uncertainty Reduction Over Standard TI) (`0/0/0`):** exact arithmetic audit (`6812f45a52a6965b`).
