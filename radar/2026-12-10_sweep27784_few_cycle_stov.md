# Sweep #27784 — Propagation of Few-Cycle Spatiotemporal Optical Vortices (`arXiv:2612.09041`, Cycle #3103)

- **Date:** 2026-12-10
- **Paper:** *Propagation of Few-Cycle Spatiotemporal Optical Vortices*, `arXiv:2612.09041` (`Optics (physics.optics)`)
- **Contribution:** [#24993 — `contributions/2026-12-10_few_cycle_stov/NOTE.md`](../contributions/2026-12-10_few_cycle_stov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27689` | **Verifier SHA-256:** `9f9d054990ad01eb68060ecafd62b687c9881d202ba266f3e5ff6d9e6728f16d`
- **Verification:** **CLEAN PASS** — `python -W error verify_few_cycle_stov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FewCycleSTOV.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spatiotemporal optical vortex suites confirming Hermite recurrence up to l=5, Gaussian waist-plus-curvature norm conservation, and core intensity vanishing at origin
- Formalized 20 Init-only Lean 4.36.0 theorems including hermite_three_recurrence, beam_waist_pos_at_prop, and vortex_core_modulus_nonneg (ALL_ZERO_BAD)
