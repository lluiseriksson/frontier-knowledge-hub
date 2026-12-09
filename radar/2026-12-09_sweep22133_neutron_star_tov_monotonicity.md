# Sweep #22133 — Distinguishability of Neutron Star Equations of State with Next-Generation Gravitational-Wave Detectors (`arXiv:2612.10954`, Cycle #2346)

- **Date:** 2026-12-09
- **Paper:** *Distinguishability of Neutron Star Equations of State with Next-Generation Gravitational-Wave Detectors*, `arXiv:2612.10954` (`Neutron Star Equations of State & TOV Tidal Deformability (nucl-th, astro-ph.HE, gr-qc)`)
- **Contribution:** [#20082 — `contributions/2026-12-09_neutron_star_tov_monotonicity/NOTE.md`](../contributions/2026-12-09_neutron_star_tov_monotonicity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22163` | **Verifier SHA-256:** `9e6613059e29b0f36dca9488cb61ca64afab2d5350f24dbee203db3dfe255120`
- **Verification:** **CLEAN PASS** — `python -W error verify_neutron_star_tov_monotonicity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeutronStarTovMonotonicity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q TOV hydrostatic gradient profiles and RMF effective-mass lower-bound certificates confirming Schwarzschild positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including tovNum_mono_pres, rmf_complete_sq, and rmf_floor_attained (ALL_ZERO_BAD)
