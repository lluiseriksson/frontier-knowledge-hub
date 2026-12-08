# Cycle #2063 — Arbitrary Wave Compounding 3D Time-of-Flight Beamforming Bounds (`arXiv:2612.11589`)

- **Paper:** Hatim Belgharbi, Rebecca M. Jones-Sinnott, Francisco Santibanez, Paul A. Dayton, Gianmarco F. Pinton, *Arbitrary Wave Compounding for 4D Transcranial Functional Ultrasound Imaging*, [`arXiv:2612.11589`](https://arxiv.org/abs/2612.11589) (`physics.med-ph`, `eess.IV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_arbitrary_wave_compounding_tof.py`](./verify_arbitrary_wave_compounding_tof.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ArbitraryWaveCompoundingTof.lean`](./lean/ArbitraryWaveCompoundingTof.lean)

## Verified Core Results
1. **Receive Leg & Geometric Transmit Time-of-Flight (`eq:tau-rx`, `eq:tau-tx-geom`):** Exact rational checks on `c^2 tau_rx^2 = ||r - r_i||_2^2`, element symmetry, Cauchy-Schwarz distance bound `||r - r_i||^2 + ||r - r_j||^2 >= (1/2)||r_i - r_j||^2`, and minimum geometric transmit arrival time.
2. **Round-Trip Compounding Travel-Time Enclosures (`eq:das-general`):** Verifies nonnegativity and element-wise monotonicity of total round-trip delay `tau_tx(r) + tau_rx(r, r_i)`.
