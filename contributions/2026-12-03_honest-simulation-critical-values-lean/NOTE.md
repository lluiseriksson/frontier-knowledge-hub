# Naive & Honest Critical Values for Simulation-Based Tests with Nuisance Parameters: Constructive Lean 4 Universal Honest Supremum Critical-Value Optimality, Finite-B Monte Carlo Type-I Control & Zero-Axiom [] Calibration Kernel

- **Original Paper:** Ruiqi Zhao, [arXiv:2612.03703](https://arxiv.org/abs/2612.03703)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f3f0c3299b73f31`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_honest_simulation_critical_values.py`](src/verify_honest_simulation_critical_values.py), [`lean/HonestSimulationCriticalValues.lean`](lean/HonestSimulationCriticalValues.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruiqi Zhao ([arXiv:2612.03703](https://arxiv.org/abs/2612.03703), *Naive and honest critical values for simulation-based tests with nuisance parameters*) analyzes finite-simulation calibration of naive versus honest supremum critical values over nuisance parameter spaces.

## Our Verified Contribution

1. **Universal Honest Supremum Critical-Value Least-Upper-Bound Theorem Over Nuisance Grids (`q_i <= c_honest` & Minimal Among All Uniformly Valid Thresholds), Universal Finite-`B` Monte Carlo Type-I Error Control `floor(alpha*(B+1)) / (B+1) <= alpha` & Zero-Axiom `[]` Naive-vs-Honest (`19/10 < 5/2`) Calibration Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact finite-simulation validity.
2. **Nuisance Supremum vs Naive Plug-In & `B = 19, 39, 99, 199` Monte Carlo `p`-Value Validity Audit (Python `0/0/0`):** certifies exact type-I error control.
