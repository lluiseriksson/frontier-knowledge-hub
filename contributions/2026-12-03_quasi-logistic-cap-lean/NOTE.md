# Quasi-Logistic Population and Capital Dynamics with Finite Investor Lifetimes: Constructive Lean 4 Universal Delayed-Redemption Active-Cohort Nonnegativity/Ceiling & Inflow Telescoping Identity

- **Original Paper:** Bernhard R. Parodi, [arXiv:2612.02219](https://arxiv.org/abs/2612.02219)
- **Date (UTC):** 2026-12-03T17:03:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1c238f5086df256f`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_quasi_logistic_cap.py`](src/verify_quasi_logistic_cap.py), [`lean/QuasiLogisticCap.lean`](lean/QuasiLogisticCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bernhard R. Parodi ([arXiv:2612.02219](https://arxiv.org/abs/2612.02219), *Quasi-Logistic Population and Capital Dynamics with Finite Investor Lifetimes*) derive closed-form delayed-redemption active-population trajectories and show finite-horizon capital solvency can hold even when payout rate exceeds market return.

## Our Verified Contribution

1. **Universal Delayed-Redemption Active-Cohort Nonnegativity/Ceiling & Inflow Telescoping Identity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Quasi-Logistic Hump & Finite-Horizon Solvency Audit (Python `0/0/0`, `1c238f5086df256f`):** exact-Q/integer verification.
