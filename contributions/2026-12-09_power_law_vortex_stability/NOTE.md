# The Stability and Uniqueness of the Power-Law Vortex (`arXiv:2612.10078`)

- **Cycle:** `#2705` | **Contrib:** `#22310` | **Sweep:** `#24716`
- **Opportunity ID:** `OPP-2026-12-09-24621`
- **Domain:** `Analysis of PDEs & Functional Analysis, Power-Law Vortex Stability (math.AP, math.FA)`
- **Python Verifier (`-W error`):** [`verify_power_law_vortex.py`](./verify_power_law_vortex.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b6bb6f33057e2dbb7f702f1b90e9ebb40455ed4eeb4bb233a55cb16130386975`
- **Lean 4.36.0 Module:** [`lean/PowerLawVortexStability.lean`](./lean/PowerLawVortexStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies self-similar power-law vortex parameters a = alpha*(2-alpha), cleared b/c Sobolev coupling, and m >= 3 centrifugal separation.

- Verified 3 exact-Q suites covering 4 vortex parameter triples, 45 self-similar log-derivative PDE balances, and 108 azimuthal barrier separations
- Formalized 20 Init-only Lean 4.36.0 theorems including paramA_le_square, cleared_bc_shift_identity, and angular_barrier_strict_m3 (ALL_ZERO_BAD)
