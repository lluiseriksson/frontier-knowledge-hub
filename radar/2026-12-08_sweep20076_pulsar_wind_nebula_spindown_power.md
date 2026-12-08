# Sweep #20076 — Generating a synthetic population of gamma-ray pulsar wind nebulae and halos (`arXiv:2612.11600`, Cycle #2069)

- **Date:** 2026-12-08
- **Paper:** *Generating a synthetic population of gamma-ray pulsar wind nebulae and halos*, `arXiv:2612.11600` (`Pulsar Wind Nebula Astrophysics & Dipole Spindown (astro-ph.HE)`)
- **Contribution:** [#18580 — `contributions/2026-12-08_pulsar_wind_nebula_spindown_power/NOTE.md`](../contributions/2026-12-08_pulsar_wind_nebula_spindown_power/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20106` | **Verifier SHA-256:** `251c84804fcee09e6924572c8e5f579e695f815ef444f3805eead26195e74f2a`
- **Verification:** **CLEAN PASS** — `python -W error verify_pulsar_wind_nebula_spindown_power.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PulsarWindNebulaSpindownPower.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q decaying-field dipole spindown curves and three-phase radius exponent ordering 12/10 > 10/10 > 3/10
- Formalized 20 Init-only Lean 4.36.0 theorems including spindownMag_double_spin, bfieldMixNum_le_max, and exp_order_0_1 (ALL_ZERO_BAD)
