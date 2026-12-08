# Directed Nonlinear Laplacian Flow for Bilevel Congestion Network Design (arXiv:2612.08015)

- **Source:** Oren E. Livne, *A Near-Linear-Time Solver for Bilevel Congestion Network Design via Directed Nonlinear Laplacian Flow* ([arXiv:2612.08015](https://arxiv.org/abs/2612.08015))
- **Python verifier:** [verify_directed_nonlinear_laplacian_flow.py](verify_directed_nonlinear_laplacian_flow.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [DirectedNonlinearLaplacianFlow.lean](lean/DirectedNonlinearLaplacianFlow.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact structural Proposition `prop:laplacian`: the Newton Jacobian of the directed rectified user equilibrium $B\rho(B^\top\phi - \tau) = d$ equals $J = B\,\mathrm{diag}(\rho')\,B^\top = \sum_a \rho'_a (e_{t(a)} - e_{h(a)})(e_{t(a)} - e_{h(a)})^\top$, symmetric and positive semidefinite regardless of arc direction.
2. Verifies incidence Kirchhoff conservation $1^\top d = 0$, dead-zone cutoff invariance ($\rho'_a = 0$ when potential drop $\le t_a^0$), constant potential shift nullspace, and orientation-reversal invariance of $J$.
3. Formalizes arc-reversal invariance $(x_t - x_h)^2 = (x_h - x_t)^2$, PSD quadratic energy, dead-zone partitioning, and contraction bounds across 20 Init-only Lean 4.36.0 theorems.
