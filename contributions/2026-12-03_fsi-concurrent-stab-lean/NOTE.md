# A Concurrent Loosely Coupled Scheme for Fluid-Structure Interaction with Unconditional Stability and Optimal Temporal and L^2 Convergence: Constructive Lean 4 Universal Energy Polarization Identity & Unconditional Discrete Dissipation (u1^2 <= u0^2)

- **Original Paper:** Shihan Guo, Thomas Richter, [arXiv:2612.01683](https://arxiv.org/abs/2612.01683)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e0131c7b77ac7550`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fsi_concurrent_stab.py`](src/verify_fsi_concurrent_stab.py), [`lean/FsiConcurrentStab.lean`](lean/FsiConcurrentStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shihan Guo, Thomas Richter ([arXiv:2612.01683](https://arxiv.org/abs/2612.01683), *A Concurrent Loosely Coupled Scheme for Fluid-Structure Interaction with Unconditional Stability and Optimal Temporal and L^2 Convergence*) construct a concurrent loosely coupled fluid-thick-structure interaction scheme achieving unconditional stability and optimal temporal/L^2 convergence.

## Our Verified Contribution

1. **Universal Energy Polarization Identity & Unconditional Discrete Dissipation (u1^2 <= u0^2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Robin-Stabilized Added-Mass Polarization & Damping Audit (Python `0/0/0`, `e0131c7b77ac7550`):** exact-Q/integer verification.
