# Which errors matter: recovering and certifying spin-orbit multiplets from quantum-selected spaces (`arXiv:2612.09991`)

- **Cycle:** `#2737` | **Contrib:** `#22757` | **Sweep:** `#25193`
- **Opportunity ID:** `OPP-2026-12-09-25098`
- **Domain:** `Condensed Matter & Quantum Many-Body, Spin-Orbit Multiplet Certificates (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_spin_orbit_certificates.py`](./verify_spin_orbit_certificates.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e45fc4b587ccb720b0ef40df2e43c836bd65434746af305744af5c112a63ff57`
- **Lean 4.36.0 Module:** [`lean/SpinOrbitMultipletCerts.lean`](./lean/SpinOrbitMultipletCerts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies C(20,6)=38,760 four-operator dimensions, Bessel orthogonal support floor (5/9), and Weinstein-Temple multiplet brackets ([1/4, 1/3]).

- Verified 3 exact-Q suites over d^4/d^5 combinatorics (38,760), rational orthonormal subspace support floors (orth=5/9), and certified eigenvalue widths
- Formalized 20 Init-only Lean 4.36.0 theorems including delta_reconstruct_excited_sum, bessel_support_floor_monotone, and certLower_le_rayleigh (ALL_ZERO_BAD)
