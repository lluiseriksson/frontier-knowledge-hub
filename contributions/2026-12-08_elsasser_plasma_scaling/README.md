# Cycle #1989 — Modified Iroshnikov–Kraichnan Elsässer Plasma Scaling (`arXiv:2612.11571`)

- **Paper:** Olivier Coquand, *Towards unification of our understanding of scaling in plasmas: the modified Iroshnikov-Kraichnan model*, [`arXiv:2612.11571`](https://arxiv.org/abs/2612.11571) (`physics.plasm-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_elsasser_plasma_scaling.py`](./verify_elsasser_plasma_scaling.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/ElsasserPlasmaScaling.lean`](./lean/ElsasserPlasmaScaling.lean)

## Verified Core Results
1. **Elsässer Energy & Cross-Helicity Identities (`z = u - b`, `w = u + b`):** Vector fields reconstruct $\mathbf{u} = \frac{1}{2}(\mathbf{w}+\mathbf{z})$ and $\mathbf{b} = \frac{1}{2}(\mathbf{w}-\mathbf{z})$, preserving total MHD energy $\|\mathbf{w}\|^2 + \|\mathbf{z}\|^2 = 2(\|\mathbf{u}\|^2 + \|\mathbf{b}\|^2)$ and cross-helicity $\|\mathbf{w}\|^2 - \|\mathbf{z}\|^2 = 4(\mathbf{u}\cdot\mathbf{b})$.
2. **Viscosity–Resistivity Matrix & Symplectic Projection Algebra (`Sigma_1`, `Sigma_3`, `Sigma_0^(1)`, `Sigma_0^(2)`):** For $\nu_\pm = (\nu \pm \eta)/2$, the Elsässer diffusion matrix $\nu_+ \mathbb{I} + \nu_- \Sigma_1$ has exact eigenvalues $\{\nu, \eta\}$, trace $2\nu_+ = \nu+\eta$, and determinant $\nu_+^2 - \nu_-^2 = \nu\eta$, while block generators satisfy $\Sigma_1^2 = \Sigma_3^2 = \mathbb{I}$, $\Sigma_1\Sigma_3 + \Sigma_3\Sigma_1 = 0$, and complementary divergence projectors $\Sigma_0^{(1)} + \Sigma_0^{(2)} = \mathbb{I}$, $\Sigma_0^{(1)}\Sigma_0^{(2)} = 0$.
3. **Renormalized Propagator Determinant (`eqG2`):** The retarded Elsässer Green matrix inverse polynomial $(\mathrm{i}\omega + \nu_+ p^2)^2 - \nu_-^2 p^4 + (\mathbf{p}\cdot\Psi_0)^2$ factors at zero Alfvén shift $\Psi_0 = 0$ into $(\mathrm{i}\omega + \nu p^2)(\mathrm{i}\omega + \eta p^2)$.
