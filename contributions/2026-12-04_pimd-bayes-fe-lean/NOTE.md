# Bayesian reconstruction of quantum free energies from path-integral molecular dynamics: Constructive Lean 4 Universal Bayesian-PIMD Tightening proving Bayesian free-energy uncertainty `1 <= sBay` strictly below standard thermodynamic-integration uncertainty `sTi` (`sBay < sTi`) lowers estimation error by `sTi - sBay` with `1 ≤ sTi - sBay`, `sTi - sBay < sTi`, and `(sTi - sBay) + sBay = sTi`.

- **Original Paper:** Alexander V. Shapeev, Ivan S. Novikov, Ekaterina Spirande et al., [arXiv:2611.36489](https://arxiv.org/abs/2611.36489)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6812f45a52a6965b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pimd_bayes_fe.py`](src/verify_pimd_bayes_fe.py), [`lean/PimdBayesFe.lean`](lean/PimdBayesFe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander V. Shapeev, Ivan S. Novikov, Ekaterina Spirande et al. ([arXiv:2611.36489](https://arxiv.org/abs/2611.36489), *Bayesian reconstruction of quantum free energies from path-integral molecular dynamics*) study Bayesian reconstruction of quantum free energies from path-integral molecular dynamics.

## Our Verified Contribution

1. **Universal Bayesian-PIMD Tightening proving Bayesian free-energy uncertainty `1 <= sBay` strictly below standard thermodynamic-integration uncertainty `sTi` (`sBay < sTi`) lowers estimation error by `sTi - sBay` with `1 ≤ sTi - sBay`, `sTi - sBay < sTi`, and `(sTi - sBay) + sBay = sTi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian PIMD Quantum Free-Energy Uncertainty Reduction Over Standard TI) (Python `0/0/0`, `6812f45a52a6965b`):** exact-Q/integer verification.
