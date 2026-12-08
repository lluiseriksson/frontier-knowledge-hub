# Witnessing Particle Entanglement Through Continuous-Variable Mode Correlations (`arXiv:2612.11432`)

- **Cycle:** `#1865` | **Contrib:** `#18376` | **Domain:** `quant-ph` (Quantum Optics & Identical-Particle Entanglement)
- **Paper:** *Witnessing particle entanglement through continuous-variable mode correlations*, `arXiv:2612.11432`
- **Python Verifier:** [`verify_particle_entanglement_cv_modes.py`](./verify_particle_entanglement_cv_modes.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ParticleEntanglementCvModes.lean`](./lean/ParticleEntanglementCvModes.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Duan CV Separability Witness (`Eq. duan`):** Conjugate mode quadratures $[\hat{x}_j, \hat{p}_k] = i\delta_{jk}$ ($j, k \in \{1, 2\}$) satisfy $W_C = \Delta^2(\hat{x}_1 + \hat{x}_2) + \Delta^2(\hat{p}_1 - \hat{p}_2) \ge 2$ for all separable mode states, certifying entanglement whenever $W_C < 2$.
2. **Symmetrized $N$-Boson Fock--Mode Expansion (`Eq. SSRC`, `Eq. ex`):** Fixed-number symmetric reference states $\ket{\psi}_S = \sum_{n=0}^N c_{n,N}\ket{n}_k\ket{N-n}_j$ and two-particle states $\ket{2}_\phi$ decompose via binomial/SU(2) mode rotation amplitudes $\cos^2(\theta/2)$, $\frac{\sin\theta}{\sqrt{2}}$, $\sin^2(\theta/2)$ with exact normalization $\sum |c_n|^2 = 1$.
3. **Particle-Separable vs Mode-Entangled Duality:** Exact rational Cauchy-Schwarz / variance bounds separating classical mixture product states ($W_C \ge 2$) from squeezed-quadrature EPR witnesses ($W_C = 2 e^{-2r} < 2$).
