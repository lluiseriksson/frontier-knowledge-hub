# Cycle #1992 — Finite-Mirror Diffraction Loss & Mode Shifts in Open Optical Resonators (`arXiv:2612.11550`)

- **Paper:** Jannik Ströhle, Michael Gaida, Benjamin A. Stickler, *Theory of finite-mirror effects in open optical resonators*, [`arXiv:2612.11550`](https://arxiv.org/abs/2612.11550) (`physics.optics`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_finite_mirror_open_resonator.py`](./verify_finite_mirror_open_resonator.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/FiniteMirrorOpenResonator.lean`](./lean/FiniteMirrorOpenResonator.lean)

## Verified Core Results
1. **Finite-Mirror Complex Wavenumber Shift & Diffraction Excess (`EqDKPRL`, `KMaster`):** For aperture spillover fraction $I_j = e^{-X_j^2} \in (0, 1/2)$, exact rational loss ratio $\rho_j = (1 - I_j)/(1 - 2 I_j) = 1 + I_j/(1 - 2 I_j) > 1$ governs $\Delta k_j = \frac{\mathrm{i}}{L}\ln\frac{1 - 2 I_j}{1 - I_j}$, giving strict imaginary decay $\operatorname{Im}(\Delta k_j) > 0$ ($\ln\frac{1-I_j}{1-2I_j} > 0$) and additive perturbation $\kappa_j \simeq k_j + \Delta k_j$.
2. **Purcell Cooperativity & Collective Dicke State Normalization:** Purcell enhancement $C(\omega) = \Gamma_j(\omega)/\Gamma_0(\omega)$ and $N$-emitter single-excitation state normalization $\sum_{j=1}^N |c_j|^2 = 1$ with rational Cauchy-Schwarz coupling bounds.
