# Cycle #2003 — Wigner Phase-Space Trace Identity & GRW/CSL Free Transport (`arXiv:2612.11627`)

- **Paper:** Dibyajyoti Mech, *Phase-Space Analysis of the GRW and CSL Models*, [`arXiv:2612.11627`](https://arxiv.org/abs/2612.11627) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_grw_csl_phase_space.py`](./verify_grw_csl_phase_space.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/GrwCslPhaseSpace.lean`](./lean/GrwCslPhaseSpace.lean)

## Verified Core Results
1. **Wigner Inner-Product Trace & Cauchy–Schwarz Bounds (`a1_derivations`):** For Wigner transforms of finite-dimensional Hermite/rational density operators, $\operatorname{Tr}(\hat{\rho}_a \hat{\rho}_b) = 2\pi\hbar \iint W_a W_b\,dx\,dp$ holds identically under marginal projection $\int W\,dx = \langle p|\hat\rho|p\rangle$ and bounded peak $|W(x,p)| \le \frac{1}{\pi\hbar}$.
2. **Free Liouville–Moyal Symplectic Transport & GRW/CSL Variance Growth:** Free evolution $W(x,p,t) = W_0(x - p t/m, p)$ preserves phase-space area, marginals, and purity $\operatorname{Tr}(\rho^2)$, whereas spontaneous collapse Gaussian kernels strictly increase momentum dispersion while shrinking off-diagonal spatial coherence.
