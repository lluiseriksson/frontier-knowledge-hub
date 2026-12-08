# Gravitational waves from the nonspherical collapse of halos in the LambdaCDM Universe (`arXiv:2612.11263`)

- **Cycle:** `#2206` | **Contrib:** `#18872` | **Sweep:** `#20658`
- **Opportunity ID:** `OPP-2026-12-08-20688`
- **Domain:** `Cosmological Halo Collapse & Gravitational Waves (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_zeldovich_halo_quadrupole_trace.py`](./verify_zeldovich_halo_quadrupole_trace.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b47e7c3c01b42dd1fdbe9efe0371851af41ba7a6e2b4281e4ba8976078718eb1`
- **Lean 4.36.0 Module:** [`lean/ZeldovichHaloQuadrupoleTrace.lean`](./lean/ZeldovichHaloQuadrupoleTrace.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Zel'dovich ellipsoidal quadrupole tracelessness Q_{ii} = 0, isotropic collapse vanishing, and non-negative GW Frobenius power.

- Verified 3 exact-Q Zel'dovich collapse geometries confirming exact quadrupole trace vanishing and diagonal isotropy cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including qTraceScaled_zero, qDiagScaled_isotropic, and gwPowDen_nonneg (ALL_ZERO_BAD)
