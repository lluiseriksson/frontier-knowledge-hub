# Chaotic tumbling of a dielectric spheroid driven by optical radiative forces (`arXiv:2612.10260`)

- **Cycle:** `#2635` | **Contrib:** `#21870` | **Sweep:** `#24201`
- **Opportunity ID:** `OPP-2026-12-09-24106`
- **Domain:** `Optics & Nonlinear Dynamics, Optical Radiative Torque (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_spheroid_optical_tumbling_torque.py`](./verify_spheroid_optical_tumbling_torque.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7ebb6e32fd01d4efc2609f53c256a70bcd8bbbc3ba11a5b97f4064dd24fab589`
- **Lean 4.36.0 Module:** [`lean/SpheroidOpticalTumblingTorque.lean`](./lean/SpheroidOpticalTumblingTorque.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dissipative pendulum energy decay dE/dtau = -b*omega^2 <= 0, critical damping C1^2 = 8*M0*I1, and modulated peak/trough envelope.

- Verified 3 exact-Q damping discriminant b^2 - 4, modulated radiative torque bounds, and negative energy dissipation power checks
- Formalized 20 Init-only Lean 4.36.0 theorems including power_nonpos, power_strict_neg, and critical_eight_prod (ALL_ZERO_BAD)
