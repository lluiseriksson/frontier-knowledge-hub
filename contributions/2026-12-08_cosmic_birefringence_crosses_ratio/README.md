# Cycle #2151 — Cosmic Birefringence Angle & Normalized Ratio (`arXiv:2612.11407`)

- **Paper:** Neal Jackson, Richard A. Battye, Adam J. Moss, Ian W.A. Browne, *Standard Crosses (+) and tracks (=): using jet-powered radio sources to constrain Cosmic Birefringence*, [`arXiv:2612.11407`](https://arxiv.org/abs/2612.11407) (`astro-ph.CO`, `astro-ph.GA`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_cosmic_birefringence_crosses_ratio.py`](./verify_cosmic_birefringence_crosses_ratio.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CosmicBirefringenceCrossesRatio.lean`](./lean/CosmicBirefringenceCrossesRatio.lean)

## Verified Core Results
1. **Axion-Photon Birefringence Angle (`eq:betaz`):** Exact checks on $\beta(z) = \frac{g}{2}(\phi(t_0) - \phi(t(z)))$, additive field telescoping across redshift bins, and zero-angle identity at $z = 0$.
2. **CMB-Normalized Ratio `R(z)` (`eq:R`, `f(y)`):** Exact algebraic cancellation $R(z) = \frac{\phi(t_0) - \phi(t(z))}{\phi(t_0) - \phi(t_{\text{rec}})} = \frac{f(y_0) - f(y(z))}{f(y_0) - 1}$ normalizing to $R(0) = 0$ and $R(z_{\text{rec}}) = 1$.
