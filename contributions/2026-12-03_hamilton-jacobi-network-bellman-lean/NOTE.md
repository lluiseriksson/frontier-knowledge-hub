# Stationary Hamilton-Jacobi Equations on Infinite Locally Finite Networks: Constructive Lean 4 Universal Bellman Eikonal Subsolution, Monotone Comparison & Shift-Equivariance + Zero-Axiom [] 5-Vertex Viscosity Fixed-Point Kernel

- **Original Paper:** Zhiheng Wang, [arXiv:2612.04100](https://arxiv.org/abs/2612.04100)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`118260f3b347cd4f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hamilton_jacobi_network_bellman.py`](src/verify_hamilton_jacobi_network_bellman.py), [`lean/HamiltonJacobiNetworkBellman.lean`](lean/HamiltonJacobiNetworkBellman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiheng Wang ([arXiv:2612.04100](https://arxiv.org/abs/2612.04100), *Stationary Hamilton--Jacobi Equations on Infinite Locally Finite Networks*) characterizes global viscosity solutions of stationary Hamilton-Jacobi equations on infinite locally finite metric networks via discrete vertex Bellman systems.

## Our Verified Contribution

1. **Universal Network Bellman Eikonal Subsolution Bounds `u_b - u_a <= w_ab`, Universal Monotone Comparison & Additive Shift-Equivariance `T(u+c) = T(u)+c` (`L^infty` Non-Expansiveness) & Zero-Axiom `[]` 5-Vertex Viscosity Fixed-Point `u = (0, 3, 5, 4, 2)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the comparison and contraction principles of discrete metric-network viscosity equations.
2. **5-Vertex Metric-Network Value-Iteration Convergence, Edge-Wise 1-Lipschitz Subsolution & `L^infty` Non-Expansiveness Audit (Python `0/0/0`):** certifies exact Bellman fixed points.
