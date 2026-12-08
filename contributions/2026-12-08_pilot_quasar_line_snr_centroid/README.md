# Cycle #2079 — PILOT Quasar Metal-Line Equivalent Width, Centroid Bracket & SNR (`arXiv:2612.11632`)

- **Paper:** Francesco Pistis, Michele Fumagalli, Matteo Fossati et al., *PILOT: Physically-Informed Line identificatiOn Tool. A physically motivated classifier for metal lines in quasar spectra*, [`arXiv:2612.11632`](https://arxiv.org/abs/2612.11632) (`astro-ph.GA`, `astro-ph.IM`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pilot_quasar_line_snr_centroid.py`](./verify_pilot_quasar_line_snr_centroid.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PilotQuasarLineSnrCentroid.lean`](./lean/PilotQuasarLineSnrCentroid.lean)

## Verified Core Results
1. **Equivalent Width & Flux-Deficit Positivity (`main.tex` eq. `W_r`):** Exact rational checks on `W_r = Delta_lambda sum (1 - f_i)` and exact flux-deficit nonnegativity when normalized flux `f_i <= 1`.
2. **Flux-Weighted Observed Wavelength Centroid (`lambda_obs`):** Exact convex combination proof that whenever absorption deficit weights `1 - f_i >= 0` with `W_r > 0`, `lambda_obs in [lambda_min, lambda_max]`, and exact squared-SNR monotonicity.
