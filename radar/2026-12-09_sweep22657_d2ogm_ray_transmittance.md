# Sweep #22657 — D2-OGM: Dual-Domain Occupancy Grid Mapping (`arXiv:2612.10783`, Cycle #2425)

- **Date:** 2026-12-09
- **Paper:** *D2-OGM: Dual-Domain Occupancy Grid Mapping*, `arXiv:2612.10783` (`Dual-Domain Volumetric Ray Occupancy Mapping (cs.RO)`)
- **Contribution:** [#20551 — `contributions/2026-12-09_d2ogm_ray_transmittance/NOTE.md`](../contributions/2026-12-09_d2ogm_ray_transmittance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22247` | **Verifier SHA-256:** `a0239f4429f18ab09c7e837271668ad46e862c3ed980fc1d19b3f8643f08885b`
- **Verification:** **CLEAN PASS** — `python -W error verify_d2ogm_ray_transmittance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true D2OgmRayTransmittance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q volumetric ray conservation, Cartesian forward-sensor product identity, and ReLU dual-domain boundary checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ray_three_step_conservation, pass_step_antitone, and relu_diff_le_self (ALL_ZERO_BAD)
