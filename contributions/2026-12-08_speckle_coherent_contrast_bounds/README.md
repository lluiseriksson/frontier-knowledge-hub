# Cycle #2168 — Coherent vs. Incoherent Speckle Optical Transport (`arXiv:2612.11380`)

- **Paper:** Mark Bashkansky, Hannah Aly, Andrew C. R. Pipino, Adam T. Black, J. Reintjes, *Overcoming Coherent Rayleigh Speckle Limitations for Resolution Beyond the Sparrow Criterion*, [`arXiv:2612.11380`](https://arxiv.org/abs/2612.11380) (`physics.optics`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_speckle_coherent_contrast_bounds.py`](./verify_speckle_coherent_contrast_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SpeckleCoherentContrastBounds.lean`](./lean/SpeckleCoherentContrastBounds.lean)

## Verified Core Results
1. **Incoherent vs. Coherent Optical Transport (`eq:incoherent_transport`, `eq:coherent_transport`):** Exact two-point discrete PSF verification decomposing $|u_1 t_1 h_1 + u_2 t_2 h_2|^2$ into incoherent intensity sum $J_{\text{incoh}} = I_1|t_1 h_1|^2 + I_2|t_2 h_2|^2 \ge 0$ plus bounded interference cross term $2\mathrm{Re}(\bar a_1 a_2)$.
2. **Rayleigh Speckle PDF Positivity & Contrast Bound (`eq:rayleigh_dist`):** Exact checks on $J_{\text{coh}} \le 2 J_{\text{incoh}}$ upper bound by Cauchy-Schwarz on two-source coherent imaging.
