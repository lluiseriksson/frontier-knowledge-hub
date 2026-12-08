# Small-scale fluctuation dynamos in the stratified and dilute intracluster medium (`arXiv:2612.11395`)

- **Cycle:** `#2159` | **Contrib:** `#18825` | **Sweep:** `#20611`
- **Opportunity ID:** `OPP-2026-12-08-20641`
- **Domain:** `Intracluster MHD Turbulence & Braginskii Viscosity (astro-ph.CO, physics.plasm-ph)`
- **Python Verifier (`-W error`):** [`verify_braginskii_mhd_traceless_tensor.py`](./verify_braginskii_mhd_traceless_tensor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=df14583045ce072ae8adcf5ab8f1c4e8aa8a4242f2dd50d2eccb922cd907056d`
- **Lean 4.36.0 Module:** [`lean/BraginskiiMhdTracelessTensor.lean`](./lean/BraginskiiMhdTracelessTensor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Braginskii anisotropic viscous stress exact symmetry, zero trace Tr(b b - (1/3)I) = 0, and isotropic+magnetic pressure positivity.

- Verified 3 exact-Q Pythagorean unit magnetic direction Braginskii tensors checking exact zero trace and 3x3 symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including bbTrace3Scaled_zero, bragCoeff_isotropic, and totalPress_ge_p (ALL_ZERO_BAD)
