# Cycle #2192 — SS 433 Jet Stokes Polarisation Dilution Bounds (`arXiv:2612.11293`)

- **Paper:** Navya Raj, Sayantan Bhattacharya, Sudip Bhattacharyya, *Precessing thermal jets dilute scattered light in SS 433: IXPE upper limits on core polarisation*, [`arXiv:2612.11293`](https://arxiv.org/abs/2612.11293) (`astro-ph.HE`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_ss433_jet_polarisation_dilution.py`](./verify_ss433_jet_polarisation_dilution.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/Ss433JetPolarisationDilution.lean`](./lean/Ss433JetPolarisationDilution.lean)

## Verified Core Results
1. **Multi-Component Stokes Polarization Triangle Inequality (`PD = |sum f_i P_i e^{2i psi_i}| <= sum f_i P_i`):** Exact rational Pythagorean EVPA phasor checks proving $|Q_{\mathrm{tot}}|^2 + |U_{\mathrm{tot}}|^2 \le (\sum_i f_i P_i)^2$ across arbitrary unpolarized + polarized emission mixtures.
2. **Diluted Scattered Fraction Upper Cap (`f_s P_s < 39/1000`):** Exact checks on $f_s = 1 - f_{\mathrm{unpol}} \in [0, 1]$ dilution and monotonic cap preservation.
