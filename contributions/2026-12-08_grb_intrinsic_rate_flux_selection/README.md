# Cycle #2091 — Intrinsic Gamma-Ray Burst Detection Selection & Inverse-Square Flux Attenuation (`arXiv:2612.11665`)

- **Paper:** Eric Burns, *Intrinsic Rates of Gamma-Ray Bursts*, [`arXiv:2612.11665`](https://arxiv.org/abs/2612.11665) (`astro-ph.HE`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_grb_intrinsic_rate_flux_selection.py`](./verify_grb_intrinsic_rate_flux_selection.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GrbIntrinsicRateFluxSelection.lean`](./lean/GrbIntrinsicRateFluxSelection.lean)

## Verified Core Results
1. **Heaviside Flux Detection Selection (`eq:selection`):** Exact rational checks that `Theta[L kappa - P_lim] = 1 <-> L >= P_lim / kappa`, monotone in luminosity `L` and sensitivity attenuation `kappa`, and antitone in flux threshold `P_lim`.
2. **Cosmological Luminosity Distance Dilution (`eq:master`, `eq:selection`):** Exact check on `P_obs = L / (4 pi d_L^2 k(z))`, inverse-square distance attenuation, and `(1+z)` time-dilation suppression.
