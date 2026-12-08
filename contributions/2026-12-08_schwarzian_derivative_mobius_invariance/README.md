# Cycle #2175 — Schwarzian Derivative Exact Vanishing & Saddle Parameter (`arXiv:2612.11331`)

- **Paper:** Alireza Behtash, *Complex Saddles, Gauge Orbits, and Semiclassical Phases in Schwarzian Theory*, [`arXiv:2612.11331`](https://arxiv.org/abs/2612.11331) (`hep-th`, `quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_schwarzian_derivative_mobius_invariance.py`](./verify_schwarzian_derivative_mobius_invariance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SchwarzianDerivativeMobiusInvariance.lean`](./lean/SchwarzianDerivativeMobiusInvariance.lean)

## Verified Core Results
1. **Exact Mobius Annihilation of the Schwarzian (`eq:Sch_u`):** Exact rational jet verification of $\mathrm{Sch}(F, u) = \frac{F'''}{F'} - \frac{3}{2}\left(\frac{F''}{F'}\right)^2 = 0$ for arbitrary $SL(2,\mathbb{Q})$ fractional linear maps $F(u) = \frac{\alpha u + \beta}{\gamma u + \delta}$ with $\alpha\delta - \beta\gamma \neq 0$.
2. **Gauge-Orbit Saddle Factor (`eq:mainresult`):** Exact rational checks on $c_a = \frac{a + a^{-1}}{2} \ge 1$ (AM-GM inequality $c_a - 1 = \frac{(a-1)^2}{2a} \ge 0$) and inverse zeta scaling factor $(1 + c_a)^2 \ge 4$ for $a > 0$.
