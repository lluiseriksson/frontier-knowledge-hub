# Sweep #24723 — Estimation of brain tissue oxygen tension using perfusion and susceptibility MRI: An oxygen transport framework (`arXiv:2612.10061`, Cycle #2712)

- **Date:** 2026-12-09
- **Paper:** *Estimation of brain tissue oxygen tension using perfusion and susceptibility MRI: An oxygen transport framework*, `arXiv:2612.10061` (`Medical Physics & Biophysical Transport, Perfusion/Susceptibility MRI Oxygenation (physics.med-ph)`)
- **Contribution:** [#22317 — `contributions/2026-12-09_brain_oxygen_transport_mri/NOTE.md`](../contributions/2026-12-09_brain_oxygen_transport_mri/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24628` | **Verifier SHA-256:** `4bd1cbaa5ccb0a98b7b7dc14417c070d0f5555d8482a4a5fe84b6acacc9836bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_brain_oxygen_mri.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BrainOxygenTransportMRI.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 27 series conductance laws 1/L_tot = 1/L_c + 1/L_t, 8 consistent Fick solvers, and 5 monotone sweeps
- Formalized 20 Init-only Lean 4.36.0 theorems including steady_state_pressure_balance, capillary_exceeds_tissue_oxygen, and series_conductance_less_lc (ALL_ZERO_BAD)
