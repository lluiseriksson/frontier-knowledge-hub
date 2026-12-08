# Cycle #2137 — Shallow-Water-Exner Path-Conservative Riemann Fluctuations & CFL (`arXiv:2612.11443`)

- **Paper:** Annunziato Siviglia, *A hierarchical linearised Riemann solver for the shallow-water-Exner equations*, [`arXiv:2612.11443`](https://arxiv.org/abs/2612.11443) (`physics.flu-dyn`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_exner_riemann_path_fluctuation.py`](./verify_exner_riemann_path_fluctuation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ExnerRiemannPathFluctuation.lean`](./lean/ExnerRiemannPathFluctuation.lean)

## Verified Core Results
1. **Path-Conservative Roe/DOT Fluctuation Splitting (`eq:dot`, `eq:pathcons`):** Exact rational checks on $D^-(Q_L, Q_R) + D^+(Q_L, Q_R) = D(Q_L \to Q_R)$ with symmetric modulus dissipation $D^\mp = \frac12 (D \mp |A|\Delta Q)$ and exact conservation of jump $D^+ - D^- = |A|\Delta Q$.
2. **Shallow-Water Characteristic Polynomial & CFL Step (`eq:charpol_general`, `eq:timestep_1d`):** Exact rational check on wave-speed polynomial residual $\lambda^3 - 2u\lambda^2 + (u^2 - c^2(1 + \psi_q))\lambda - c^2 \psi_h = 0$ at fixed-bed limit $\psi_q = \psi_h = 0$ and monotone CFL time step bound.
