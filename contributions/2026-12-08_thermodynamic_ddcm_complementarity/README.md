# Cycle #1984 — Thermodynamic Admissibility & Complementarity in Data-Driven Computational Mechanics (`arXiv:2612.11538`)

- **Paper:** Roberto Federico Ausas, Ramon Codina, Pedro Balbão Bazon, Geovane Augusto Haveroth, *Contributions to Numerical Treatment of Thermodynamic Admissibility in Data-Driven Computational Mechanics*, [`arXiv:2612.11538`](https://arxiv.org/abs/2612.11538) (`math.NA`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_thermodynamic_ddcm_complementarity.py`](./verify_thermodynamic_ddcm_complementarity.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/ThermodynamicDdcmComplementarity.lean`](./lean/ThermodynamicDdcmComplementarity.lean)

## Verified Core Results
1. **Clausius-Duhem & Linearized Saddle-Point Identities:** Uniform ellipticity guarantees $\mathbf{s}\cdot\mathbf{e} = -(\mathbf{D}\mathbf{e})\cdot\mathbf{e} \le -\alpha\|\mathbf{e}\|^2 \le 0$; Newton linearization $(\nu\mathbf{s})_{\mathrm{lin}} = \nu^k \mathbf{s}^{k+1} + \nu^{k+1}\mathbf{s}^k - \nu^k\mathbf{s}^k$ has exact quadratic defect $(\nu^{k+1}-\nu^k)(\mathbf{s}^{k+1}-\mathbf{s}^k)$.
2. **PDAS / Uzawa Complementarity Algebra:** Setting $\beta(\psi)=\min(0,\psi)$ and $\nu(\psi)=\max(0,\psi)$ yields $\beta+\nu=\psi$, $\beta\nu=0$, $\nu\ge 0$, $\beta\le 0$, and invariance of the active-inactive split $(\mathcal{A},\mathcal{I})$ under any step parameter $\rho > 0$.
3. **Bounded Relative Noise Envelope:** Symmetric relative noise bounds $|\eta^s|,|\eta^e|\le\delta_u < 1$ enforce $(1-\delta_u)/(1+\delta_u) \le (1+\eta^s)/(1+\eta^e) \le (1+\delta_u)/(1-\delta_u)$.
