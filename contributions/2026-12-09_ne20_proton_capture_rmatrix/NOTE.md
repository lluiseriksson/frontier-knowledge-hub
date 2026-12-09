# Study of the astrophysical S-factor and the rate of proton radiative capture by 20Ne reaction with the use of ab initio based approach (`arXiv:2612.10636`)

- **Cycle:** `#2509` | **Contrib:** `#21014` | **Sweep:** `#23185`
- **Opportunity ID:** `OPP-2026-12-09-22711`
- **Domain:** `Nuclear Astrophysics 20Ne(p,gamma)21Na R-Matrix & S-Factor (nucl-th)`
- **Python Verifier (`-W error`):** [`verify_ne20_proton_capture_rmatrix.py`](./verify_ne20_proton_capture_rmatrix.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d1c5afb8d3c07b199932dae06deb297b7a06607aa3b333a9028c8c2b35597987`
- **Lean 4.36.0 Module:** [`lean/Ne20ProtonCaptureRMatrix.lean`](./lean/Ne20ProtonCaptureRMatrix.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthonormal channel Parseval weights sum w_k^2 = 1, exact reduced-mass kinematics mu = 20/21, and angular centrifugal monotonicity.

- Verified 3 exact-Q channel spectral Parseval norm, 20Ne+p center-of-mass reduced mass ratio, and radial wavefunction superposition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chan_basis_bilinear_add, angular_centrifugal_monotone, and spec_weight_even (ALL_ZERO_BAD)
