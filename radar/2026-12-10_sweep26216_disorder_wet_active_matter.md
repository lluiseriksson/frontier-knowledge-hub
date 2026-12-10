# Sweep #26216 — Disorder-induced long-range correlations in wet active matter (`arXiv:2612.09648`, Cycle #2870)

- **Date:** 2026-12-10
- **Paper:** *Disorder-induced long-range correlations in wet active matter*, `arXiv:2612.09648` (`Statistical & Hydrodynamic Physics, Wet Active Matter (cond-mat.stat-mech)`)
- **Contribution:** [#23635 — `contributions/2026-12-10_disorder_wet_active_matter/NOTE.md`](../contributions/2026-12-10_disorder_wet_active_matter/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26121` | **Verifier SHA-256:** `b4a97e156a482688f366888675297ad80de9ae92ca9e2235216c62bfdb9dd823`
- **Verification:** **CLEAN PASS** — `python -W error verify_disorder_wet_active.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DisorderWetActiveMatter.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Newton third-law momentum conservation, Brinkman-Stokes Fourier solve on |q|^2=9, and viscosity-drag crossover
- Formalized 20 Init-only Lean 4.36.0 theorems including fluid_total_equals_external, incompressible_projector_dot_zero, and brinkman_denom_strict_pos (ALL_ZERO_BAD)
