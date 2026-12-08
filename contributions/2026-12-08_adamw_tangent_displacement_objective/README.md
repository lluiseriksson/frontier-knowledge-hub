# Cycle #2112 — Decoupled AdamW Momentum & Feed-Forward Displacement Objective (`arXiv:2612.11502`)

- **Paper:** Yuehu Gong, *Correcting AdamW Momentum with Feed-Forward Output Displacements*, [`arXiv:2612.11502`](https://arxiv.org/abs/2612.11502) (`cs.LG`, `cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_adamw_tangent_displacement_objective.py`](./verify_adamw_tangent_displacement_objective.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/AdamwTangentDisplacementObjective.lean`](./lean/AdamwTangentDisplacementObjective.lean)

## Verified Core Results
1. **Decoupled AdamW Momentum Fixed Point & Convexity (`eq:ak`):** Exact rational checks on $M^+ = (1 - \gamma\kappa) M + \gamma(\delta - M x) x^\top$ for rank-1 fixed target $M x = \delta$ and decay mixing conservation $(1 - \gamma\kappa) + \gamma\kappa = 1$.
2. **Finite vs Tangent Displacement & Regularized Loss (`eq:finite`, `eq:tangent`, `eq:mse`):** Exact bilinear expansion $\Delta y - \Delta y_{\text{tan}} = \Delta W_d (\Delta W_u x)$ for linear activations and nonnegativity/monotonicity of $J(M_u, M_d) = \frac12\|\delta - M_d h - W_d M_u x\|_2^2 + \frac\kappa2(\|M_u\|_F^2 + \|M_d\|_F^2)$.
