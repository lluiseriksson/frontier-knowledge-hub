# Distinguishability of Neutron Star Equations of State with Next-Generation Gravitational-Wave Detectors (`arXiv:2612.10954`)

- **Cycle:** `#2346` | **Contrib:** `#20082` | **Sweep:** `#22133`
- **Opportunity ID:** `OPP-2026-12-09-22163`
- **Domain:** `Neutron Star Equations of State & TOV Tidal Deformability (nucl-th, astro-ph.HE, gr-qc)`
- **Python Verifier (`-W error`):** [`verify_neutron_star_tov_monotonicity.py`](./verify_neutron_star_tov_monotonicity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9e6613059e29b0f36dca9488cb61ca64afab2d5350f24dbee203db3dfe255120`
- **Lean 4.36.0 Module:** [`lean/NeutronStarTovMonotonicity.lean`](./lean/NeutronStarTovMonotonicity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Tolman-Oppenheimer-Volkoff pressure-gradient sign monotonicity and RMF Dirac effective mass complete-the-square floor m*_floor <= a * rmfMass2.

- Verified 3 exact-Q TOV hydrostatic gradient profiles and RMF effective-mass lower-bound certificates confirming Schwarzschild positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including tovNum_mono_pres, rmf_complete_sq, and rmf_floor_attained (ALL_ZERO_BAD)
