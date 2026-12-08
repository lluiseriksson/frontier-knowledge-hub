# Cycle #1999 — Prestrained Isogeometric Hyperelastic Cables & Incompressible Stretch Bounds (`arXiv:2612.11593`)

- **Paper:** Keon Ho Kim, Monu Jaiswal, Michael S. Sacks, Josef Kiendl, Ming-Chen Hsu, *A hyperelastic isogeometric formulation for prestrained cables: Application to chordae tendineae in heart valve dynamics*, [`arXiv:2612.11593`](https://arxiv.org/abs/2612.11593) (`math.NA`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_prestrained_cable_isogeometric.py`](./verify_prestrained_cable_isogeometric.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/PrestrainedCableIsogeometric.lean`](./lean/PrestrainedCableIsogeometric.lean)

## Verified Core Results
1. **Uniaxial Fiber Green–Lagrange Strain & Reference Prestrain Identity (`eq:cable-fiber-strain`, `eq:cable-fiber-stretch`):** $E_{11} = \frac{1}{2}(g_{11} - \mathring{g}_{11})$ and $\lambda = \sqrt{g_{11}\mathring{g}^{11}}$ satisfy exact squared identity $\lambda^2 = 1 + 2\mathring{g}^{11} E_{11}$, vanishing at unstrained metric $g_{11} = \mathring{g}_{11}$, plus tangent variation $\delta E_{11} = \mathbf{g}_1 \cdot \mathbf{w}_{,\xi}$ and positive-semidefinite geometric stiffness second variation $\Delta \delta E_{11} = \mathbf{w}_{,\xi}\cdot\Delta\mathbf{d}_{,\xi}$.
2. **Incompressible Principal Stretch Volume Conservation & Neo-Hookean Lower Bound (`eq:cable-principal-stretches`):** Under $\lambda_1 = \lambda$ and $\lambda_2 = \lambda_3 = \lambda^{-1/2}$, exact isochoric Jacobian $J = \lambda_1\lambda_2\lambda_3 = 1$ holds identically, while the uniaxial first invariant satisfies $I_1(\lambda) - 3 = (\lambda^2 + 2/\lambda - 3) = \frac{(\lambda - 1)^2(\lambda + 2)}{\lambda} \ge 0$ for all $\lambda > 0$.
