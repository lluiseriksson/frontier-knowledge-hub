# A Landsberg metric on the two-torus that is not Berwald (`arXiv:2612.08835`)

- **Cycle:** `#3188` | **Contrib:** `#25443` | **Sweep:** `#28314`
- **Opportunity ID:** `OPP-2026-12-10-28219`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_torus_nonberwald_landsberg.py`](./verify_torus_nonberwald_landsberg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1d00ebfed2b953d5d12cce3f943c40ec7c96e908f77fdd7f1b77a0c9022d481a`
- **Lean 4.36.0 Module:** [`TorusNonberwaldLandsberg.lean`](./TorusNonberwaldLandsberg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies odd Lienard oscillator dissipation symmetry d/ds(p^2+z^2) = -2*f(p)*z^2 eq:oscillator/eq:polar, primal-frame duality pairing, and non-vanishing Berwald tensor component B eq:torus-berwald.

- Verified 3 exact-Q Finsler/Lienard differential-geometric suites confirming odd dissipation cancellation and Berwald-vs-Landsberg tensor identities
- Formalized 20 Init-only Lean 4.36.0 theorems including lienard_energy_derivative, odd_damping_cancellation, and polar_arg_harmonic_neg_one (ALL_ZERO_BAD)
