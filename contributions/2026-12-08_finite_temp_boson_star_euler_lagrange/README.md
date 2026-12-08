# Cycle #2149 — Finite-Temperature Boson Star Energy Density & Quartic Potential (`arXiv:2612.11411`)

- **Paper:** Gareth Arturo Marks, Lorenzo Gavassino, Alexander Soloviev, Ulrich Sperhake, Seppe J. Staelens, *Finite-temperature boson stars*, [`arXiv:2612.11411`](https://arxiv.org/abs/2612.11411) (`gr-qc`, `cond-mat.quant-gas`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_finite_temp_boson_star_euler_lagrange.py`](./verify_finite_temp_boson_star_euler_lagrange.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FiniteTempBosonStarEulerLagrange.lean`](./lean/FiniteTempBosonStarEulerLagrange.lean)

## Verified Core Results
1. **Symmetric Stress-Energy & Energy Positivity (`constitutiverelations`):** Exact rational checks on $T^{00} = |\partial_t \phi|^2 + |\nabla \phi|^2 + V(|\phi|^2) \ge 0$ and symmetric component conservation $T^{\mu\nu} = T^{\nu\mu}$.
2. **Quartic Self-Interaction Potential & Linearized Coercivity (`EulerLagrange`, `Linearized`):** Exact rational verification of $V(\sigma^2) = m^2 \sigma^2 + \frac{\lambda}{2} \sigma^4$ monotonicity, first derivative $V'(\sigma^2) = m^2 + \lambda \sigma^2 > 0$, and second-order stability curvature $\sigma^2 V''(\sigma^2) \ge 0$ cleanly in $\mathbb{Q}$.
