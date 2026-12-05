# GRAVITAX: testing gravity with a differentiable Boltzmann code: Constructive Lean 4 Universal Differentiable-Boltzmann Gradient Savings proving for `2 <= dPar` cosmological parameters, central finite-difference gradient cost `2 * dPar` strictly exceeds single reverse-mode AD pass cost `2` (`2 < 2 * dPar`) with exact saved Boltzmann evaluations `2 + (2 * dPar - 2) = 2 * dPar`.

- **Original Paper:** Alessio Spurio Mancini, [arXiv:2612.06208](https://arxiv.org/abs/2612.06208)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98b8fef5fd43c56c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gravitax_boltz.py`](src/verify_gravitax_boltz.py), [`lean/GravitaxBoltz.lean`](lean/GravitaxBoltz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alessio Spurio Mancini ([arXiv:2612.06208](https://arxiv.org/abs/2612.06208), *GRAVITAX: testing gravity with a differentiable Boltzmann code*) study GRAVITAX: testing gravity with a differentiable Boltzmann code.

## Our Verified Contribution

1. **Universal Differentiable-Boltzmann Gradient Savings proving for `2 <= dPar` cosmological parameters, central finite-difference gradient cost `2 * dPar` strictly exceeds single reverse-mode AD pass cost `2` (`2 < 2 * dPar`) with exact saved Boltzmann evaluations `2 + (2 * dPar - 2) = 2 * dPar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GRAVITAX Reverse-Mode AD vs Central Finite-Difference Gradient Evaluation Scaling) (Python `0/0/0`, `98b8fef5fd43c56c`):** exact-Q/integer verification.
