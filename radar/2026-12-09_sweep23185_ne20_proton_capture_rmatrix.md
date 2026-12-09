# Sweep #23185 — Study of the astrophysical S-factor and the rate of proton radiative capture by 20Ne reaction with the use of ab initio based approach (`arXiv:2612.10636`, Cycle #2509)

- **Date:** 2026-12-09
- **Paper:** *Study of the astrophysical S-factor and the rate of proton radiative capture by 20Ne reaction with the use of ab initio based approach*, `arXiv:2612.10636` (`Nuclear Astrophysics 20Ne(p,gamma)21Na R-Matrix & S-Factor (nucl-th)`)
- **Contribution:** [#21014 — `contributions/2026-12-09_ne20_proton_capture_rmatrix/NOTE.md`](../contributions/2026-12-09_ne20_proton_capture_rmatrix/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22711` | **Verifier SHA-256:** `d1c5afb8d3c07b199932dae06deb297b7a06607aa3b333a9028c8c2b35597987`
- **Verification:** **CLEAN PASS** — `python -W error verify_ne20_proton_capture_rmatrix.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Ne20ProtonCaptureRMatrix.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q channel spectral Parseval norm, 20Ne+p center-of-mass reduced mass ratio, and radial wavefunction superposition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chan_basis_bilinear_add, angular_centrifugal_monotone, and spec_weight_even (ALL_ZERO_BAD)
