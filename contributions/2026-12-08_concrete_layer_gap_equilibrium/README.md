# Cycle #2155 — 3D-Printed Concrete Layer Contact Gap & Equilibrium (`arXiv:2612.11428`)

- **Paper:** Haoyou Zhang, Baolin Wan, *Graph-Based Deep Learning for Compressive Behavior of 3D-Printed Concrete Columns across Layers*, [`arXiv:2612.11428`](https://arxiv.org/abs/2612.11428) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_concrete_layer_gap_equilibrium.py`](./verify_concrete_layer_gap_equilibrium.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ConcreteLayerGapEquilibrium.lean`](./lean/ConcreteLayerGapEquilibrium.lean)

## Verified Core Results
1. **Normal Interlayer Contact Gap (`eq:g_N`):** Exact rational inner product $g_n = (\mathbf{x}^2 - \mathbf{x}^1) \cdot \mathbf{n}^1$ verification of translation invariance, non-penetration $g_n \ge 0$, and tangential orthogonality $g_{T\alpha} = 0$.
2. **Static Momentum Equilibrium (`Div P^T + rho_0 b = 0`):** Exact checks on Piola-Kirchhoff nodal equilibrium residual cancellation and two-layer virtual work sum balance.
