# Cycle #2154 — Primordial Black Hole Acoustic Horizon & Perturbed Metric (`arXiv:2612.11403`)

- **Paper:** Ilia Musco, Antonio Riotto, *The Threshold for Primordial Black Hole Formation: Acoustic Response and Shape Parameters*, [`arXiv:2612.11403`](https://arxiv.org/abs/2612.11403) (`astro-ph.CO`, `gr-qc`, `hep-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pbh_acoustic_horizon_threshold.py`](./verify_pbh_acoustic_horizon_threshold.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PbhAcousticHorizonThreshold.lean`](./lean/PbhAcousticHorizonThreshold.lean)

## Verified Core Results
1. **Conformal Longitudinal Metric Perturbation (`eq:longitudinalmetric`):** Exact verification of $g_{00}/a^2 = -(1 + 2\Psi)$ and $g_{ii}/a^2 = 1 - 2\Psi$, yielding invariant metric gap $g_{ii}/a^2 - g_{00}/a^2 = 2$ and trace shift $g_{00}/a^2 + g_{ii}/a^2 = -4\Psi$.
2. **Radiation Acoustic Horizon (`eq:soundhorizon`):** Exact rational checks on $c_s^2 = 1/3$, $\ell^2 = \tau^2 / 3$, and linearized compactness excess in radiation-dominated collapse.
