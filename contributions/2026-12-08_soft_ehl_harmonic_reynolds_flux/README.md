# Cycle #2047 — Soft EHL Harmonic Face Mobility & Discrete Reynolds Conservation (`arXiv:2612.11544`)

- **Paper:** Jacopo Bilotto, Joaquin Garcia-Suarez, Jean-Fran\c{c}ois Molinari, *A matrix-free differentiable framework for soft elastohydrodynamic lubrication*, [`arXiv:2612.11544`](https://arxiv.org/abs/2612.11544) (`physics.class-ph`, `cond-mat.soft`, `physics.comp-ph`, `physics.flu-dyn`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_soft_ehl_harmonic_reynolds_flux.py`](./verify_soft_ehl_harmonic_reynolds_flux.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SoftEhlHarmonicReynoldsFlux.lean`](./lean/SoftEhlHarmonicReynoldsFlux.lean)

## Verified Core Results
1. **Harmonic-Mean Face Mobility & HM–AM Envelope (`eq:face_mobility`, `eq:discrete_Reynolds_1`):** Exact rational checks on $m_{e,i,j} = \frac{2 a b}{a + b}$ ($a = h_{i,j}^3 > 0$, $b = h_{i+1,j}^3 > 0$) verifying exact symmetry $m_e(a,b)=m_e(b,a)$, strict sandwich $\min(a,b) \le \frac{2ab}{a+b} \le \frac{a+b}{2} \le \max(a,b)$, and exact AM–HM defect $\frac{a+b}{2} - \frac{2ab}{a+b} = \frac{(a-b)^2}{2(a+b)} \ge 0$.
2. **Conservative Finite-Volume Flux Telescoping & Symmetric Elastic Compliance (`eq:discrete_h_rate`, `eq:continuity_C`):** Exact checks that summing discrete Reynolds divergence over interior cells cancels all interior face fluxes cleanly leaving boundary fluxes, while the symmetric single-layer compliance matrix $C_{ij} = C_{ji}$ satisfies $\langle q, C p\rangle = \langle p, C q\rangle$.
