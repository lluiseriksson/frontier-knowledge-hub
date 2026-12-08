# Cycle #2195 — Rotational-Internal Schur Complement & Coriolis Completion (`arXiv:2612.11289`)

- **Paper:** Vincenzo Barone, *LOCK: A Common Contracted Basis for Rotational, Large-Amplitude, Spin, and Transition Operators*, [`arXiv:2612.11289`](https://arxiv.org/abs/2612.11289) (`physics.chem-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_schur_complement_coriolis_energy.py`](./verify_schur_complement_coriolis_energy.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SchurComplementCoriolisEnergy.lean`](./lean/SchurComplementCoriolisEnergy.lean)

## Verified Core Results
1. **Schur Complement Effective Kinetic Metric (`eq:schur`):** Exact rational checks on $S = G - \mathbf{C}^T \mathbf{I}^{-1} \mathbf{C}$ confirming $0 < S \le G$ for positive-definite rotational inertia $\mathbf{I}$ and exact completion-of-the-square equivalence $2T = \omega^T \mathbf{I}\omega + 2\omega^T\mathbf{C}\dot q + G\dot q^2 = (\omega + \rho\dot q)^T \mathbf{I} (\omega + \rho\dot q) + S\dot q^2 \ge 0$ with $\rho = \mathbf{I}^{-1}\mathbf{C}$.
2. **Rigid-Top Coriolis Decoupling:** Exact verification that $\mathbf{C} = 0$ collapses $\rho = 0$ and $S = G$.
