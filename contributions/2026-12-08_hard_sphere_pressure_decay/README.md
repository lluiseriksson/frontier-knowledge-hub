# Cycle #1988 — Hard-Sphere Binary Energy Exchange & Pressure Fluctuation Decay (`arXiv:2612.11553`)

- **Paper:** Rafail V. Abramov, *Decay of pressure fluctuations in the hard sphere collision integral*, [`arXiv:2612.11553`](https://arxiv.org/abs/2612.11553) (`cond-mat.stat-mech`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_hard_sphere_pressure_decay.py`](./verify_hard_sphere_pressure_decay.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/HardSpherePressureDecay.lean`](./lean/HardSpherePressureDecay.lean)

## Verified Core Results
1. **Binary Hard-Sphere Collision Conservation & Energy Transfer (`eq:vw`–`eq:collijp0`):** For unit impact vector $\mathbf{n}$ ($\|\mathbf{n}\|=1$) and post-collision velocities $\mathbf{v}' = \mathbf{v} + (\mathbf{n}\cdot(\mathbf{w}-\mathbf{v}))\mathbf{n}$, $\mathbf{w}' = \mathbf{w} + (\mathbf{n}\cdot(\mathbf{v}-\mathbf{w}))\mathbf{n}$, momentum $\mathbf{v}'+\mathbf{w}' = \mathbf{v}+\mathbf{w}$ and total kinetic energy $\|\mathbf{v}'\|^2 + \|\mathbf{w}'\|^2 = \|\mathbf{v}\|^2 + \|\mathbf{w}\|^2$ hold identically, with exact transfer $\|\mathbf{v}'\|^2 - \|\mathbf{v}\|^2 = (\mathbf{n}\cdot(\mathbf{v}+\mathbf{w}))(\mathbf{n}\cdot(\mathbf{w}-\mathbf{v}))$.
2. **Pairwise Pressure Fluctuation Damping & $5/6$ Ratio (`eq:collijp2`–`eq:damping_rate`):** Skew-symmetric exchange $C_{ij}[p] = \alpha_{ij}(p_j - p_i)$ preserves total mean pressure $\sum_i C_i[p] = 0$, strictly damps variance $\sum_i p_i C_i[p] = -\frac{1}{2}\sum_{i,j}\alpha_{ij}(p_i-p_j)^2 \le 0$, and matches the linear bulk-relaxation ratio $(8/3)/(16/5) = 5/6$.
