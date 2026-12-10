# Sweep #26270 — Energy conservation and wave-decay transfers in an Eulerian-Doppler wave-current model (`arXiv:2612.09523`, Cycle #2924)

- **Date:** 2026-12-10
- **Paper:** *Energy conservation and wave-decay transfers in an Eulerian-Doppler wave-current model*, `arXiv:2612.09523` (`Fluid Dynamics & Geophysical Wave-Current Modeling (physics.flu-dyn)`)
- **Contribution:** [#23689 — `contributions/2026-12-10_eulerian_doppler_wave_current/NOTE.md`](../contributions/2026-12-10_eulerian_doppler_wave_current/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26175` | **Verifier SHA-256:** `b72955e212fac5fcabf9530b41c7807e1c7cca537cdb2a122de08fa5cc678d13`
- **Verification:** **CLEAN PASS** — `python -W error verify_eulerian_doppler.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EulerianDopplerWaveCurrent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3D kinetic-interaction identity eq:kinetic_H0, wave-decay energy conservation, and surf-zone breaking ratio 1521/20000
- Formalized 20 Init-only Lean 4.36.0 theorems including kinetic_identity_1d_cleared, total_momentum_conserved_decay, and galilean_doppler_cancellation (ALL_ZERO_BAD)
