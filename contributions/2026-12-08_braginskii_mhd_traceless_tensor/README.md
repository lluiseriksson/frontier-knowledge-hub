# Cycle #2159 — Braginskii Viscous Stress Tracelessness & Total Pressure (`arXiv:2612.11395`)

- **Paper:** J. M. Kempf, F. Rincon, *Small-scale fluctuation dynamos in the stratified and dilute intracluster medium*, [`arXiv:2612.11395`](https://arxiv.org/abs/2612.11395) (`astro-ph.CO`, `physics.plasm-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_braginskii_mhd_traceless_tensor.py`](./verify_braginskii_mhd_traceless_tensor.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/BraginskiiMhdTracelessTensor.lean`](./lean/BraginskiiMhdTracelessTensor.lean)

## Verified Core Results
1. **Braginskii Pressure-Anisotropy Tensor (`eq:viscousbrag`):** Exact rational checks on $\mathbf{\Sigma}_B = 3\mu_B (\hat{\mathbf{b}}\hat{\mathbf{b}} : \nabla\mathbf{v} - \tfrac{1}{3}\nabla\cdot\mathbf{v})(\hat{\mathbf{b}}\hat{\mathbf{b}} - \tfrac{1}{3}\mathbf{I})$ symmetry and exact zero trace $\operatorname{tr}(\hat{\mathbf{b}}\hat{\mathbf{b}} - \tfrac{1}{3}\mathbf{I}) = 0$ on unit magnetic directions $\|\hat{\mathbf{b}}\| = 1$.
2. **Parallel Thermal Conduction & Magnetic Pressure (`eq:qbrag`, `eq:IDEFIXMHDmomentum`):** Exact checks on $q_{\parallel} = -\kappa_B \hat{\mathbf{b}}(\hat{\mathbf{b}}\cdot\nabla T)$ alignment and total isotropic pressure $p_{\text{tot}} = p + p_B \ge p$.
