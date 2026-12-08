# Sweep #20543 — Intrinsic Rates of Gamma-Ray Bursts (`arXiv:2612.11665`, Cycle #2091)

- **Date:** 2026-12-08
- **Paper:** *Intrinsic Rates of Gamma-Ray Bursts*, `arXiv:2612.11665` (`Gamma-Ray Burst Cosmological Selection & Flux Limits (astro-ph.HE)`)
- **Contribution:** [#18757 — `contributions/2026-12-08_grb_intrinsic_rate_flux_selection/NOTE.md`](../contributions/2026-12-08_grb_intrinsic_rate_flux_selection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20573` | **Verifier SHA-256:** `808d2ec4c0f93eb1f0fffee3582a0b33b284700901292045ee235a71a8145c02`
- **Verification:** **CLEAN PASS** — `python -W error verify_grb_intrinsic_rate_flux_selection.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GrbIntrinsicRateFluxSelection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q distance-dependent GRB threshold curves and redshift time-dilation density rates
- Formalized 20 Init-only Lean 4.36.0 theorems including detStep_mono_lum, detStep_anti_plim, and dilDen_double_dl (ALL_ZERO_BAD)
