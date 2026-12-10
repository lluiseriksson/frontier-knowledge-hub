# Energy conservation and wave-decay transfers in an Eulerian-Doppler wave-current model (`arXiv:2612.09523`)

- **Cycle:** `#2924` | **Contrib:** `#23689` | **Sweep:** `#26270`
- **Opportunity ID:** `OPP-2026-12-10-26175`
- **Domain:** `Fluid Dynamics & Geophysical Wave-Current Modeling (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_eulerian_doppler.py`](./verify_eulerian_doppler.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b72955e212fac5fcabf9530b41c7807e1c7cca537cdb2a122de08fa5cc678d13`
- **Lean 4.36.0 Module:** [`EulerianDopplerWaveCurrent.lean`](./EulerianDopplerWaveCurrent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 3D Hamiltonian kinetic-interaction identity eq:kinetic_H0, exact Legendre derivatives and Galilean Doppler cancellation yielding bath rate beta_0 = sigma - k.s independent of Eulerian current u, quadratic Stokes gap |dp|^2/(2D), and surf-zone breaking fraction gamma_br^2/8 eq:beachks.

- Verified 3 exact-Q suites covering 3D kinetic-interaction identity eq:kinetic_H0, wave-decay energy conservation, and surf-zone breaking ratio 1521/20000
- Formalized 20 Init-only Lean 4.36.0 theorems including kinetic_identity_1d_cleared, total_momentum_conserved_decay, and galilean_doppler_cancellation (ALL_ZERO_BAD)
