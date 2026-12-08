# Sweep #20002 — Friction changes the temperature partition in a liquid with nonreciprocal forces and reveals the memory of interspecies energy exchange (`arXiv:2612.11619`, Cycle #1995)

- **Date:** 2026-12-08
- **Paper:** *Friction changes the temperature partition in a liquid with nonreciprocal forces and reveals the memory of interspecies energy exchange*, `arXiv:2612.11619` (`Nonequilibrium Statistical Mechanics & Nonreciprocal Media (cond-mat.stat-mech)`)
- **Contribution:** [#18506 — `contributions/2026-12-08_nonreciprocal_friction_temp_partition/NOTE.md`](../contributions/2026-12-08_nonreciprocal_friction_temp_partition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20032` | **Verifier SHA-256:** `b793ef718e1732fde861d4fec5b52039ae9b596bd33103f43adc1ee9b46ee8c5`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonreciprocal_friction_temp_partition.py` -> `CHECKS=55`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonreciprocalFrictionTempPartition.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 55 exact-Q pseudomass ODE steady states, undamped Ivlev limits, overdamped equipartition collapse, and memory saturation curves
- Formalized 20 Init-only Lean 4.36.0 theorems including thermalExcessDiff_exact, weightedTempSum_equipartition, and exchange_fraction_den_pos (ALL_ZERO_BAD)
