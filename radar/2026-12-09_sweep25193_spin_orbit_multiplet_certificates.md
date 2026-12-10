# Sweep #25193 — Which errors matter: recovering and certifying spin-orbit multiplets from quantum-selected spaces (`arXiv:2612.09991`, Cycle #2737)

- **Date:** 2026-12-09
- **Paper:** *Which errors matter: recovering and certifying spin-orbit multiplets from quantum-selected spaces*, `arXiv:2612.09991` (`Condensed Matter & Quantum Many-Body, Spin-Orbit Multiplet Certificates (cond-mat.str-el)`)
- **Contribution:** [#22757 — `contributions/2026-12-09_spin_orbit_multiplet_certificates/NOTE.md`](../contributions/2026-12-09_spin_orbit_multiplet_certificates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25098` | **Verifier SHA-256:** `e45fc4b587ccb720b0ef40df2e43c836bd65434746af305744af5c112a63ff57`
- **Verification:** **CLEAN PASS** — `python -W error verify_spin_orbit_certificates.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpinOrbitMultipletCerts.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over d^4/d^5 combinatorics (38,760), rational orthonormal subspace support floors (orth=5/9), and certified eigenvalue widths
- Formalized 20 Init-only Lean 4.36.0 theorems including delta_reconstruct_excited_sum, bessel_support_floor_monotone, and certLower_le_rayleigh (ALL_ZERO_BAD)
