# Sweep #6560 — GRAVITAX: testing gravity with a differentiable Boltzmann code: Constructive Lean 4 Universal Differentiable-Boltzmann Gradient Savings proving for `2 <= dPar` cosmological parameters, central finite-difference gradient cost `2 * dPar` strictly exceeds single reverse-mode AD pass cost `2` (`2 < 2 * dPar`) with exact saved Boltzmann evaluations `2 + (2 * dPar - 2) = 2 * dPar`. (`arXiv:2612.06208`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Alessio Spurio Mancini ([arXiv:2612.06208](https://arxiv.org/abs/2612.06208))
- **Contribution:** `contributions/2026-12-04_gravitax-boltz-lean` (#6299)
- **Verification:** Python `0/0/0` (`98b8fef5fd43c56c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Differentiable-Boltzmann Gradient Savings proving for `2 <= dPar` cosmological parameters, central finite-difference gradient cost `2 * dPar` strictly exceeds single reverse-mode AD pass cost `2` (`2 < 2 * dPar`) with exact saved Boltzmann evaluations `2 + (2 * dPar - 2) = 2 * dPar`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GRAVITAX Reverse-Mode AD vs Central Finite-Difference Gradient Evaluation Scaling) (`0/0/0`):** exact arithmetic audit (`98b8fef5fd43c56c`).
