# Sweep #28921 — Bipolarons and superconductivity in flat bands (`arXiv:2612.08308`, Cycle #3350)

- **Date:** 2026-12-10
- **Paper:** *Bipolarons and superconductivity in flat bands*, `arXiv:2612.08308` (`Superconductivity (cond-mat.supr-con)`)
- **Contribution:** [#25935 — `contributions/2026-12-10_flat_band_bipolaron_supercond/NOTE.md`](../contributions/2026-12-10_flat_band_bipolaron_supercond/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28826` | **Verifier SHA-256:** `47223e5acdb46576c387362e3d72e61948c60c3d3326fbc1708134721ead828a`
- **Verification:** **CLEAN PASS** — `python -W error verify_flat_band_bipolaron_supercond.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FlatBandBipolaronSupercond.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q flat-band bipolaron suites confirming exact binding gap, Wannier overlap metric norm bounds, and pair-hopping mass scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including bipolaron_integer_gap, wannier_norm_ge_one, and pair_hopping_bound (ALL_ZERO_BAD)
