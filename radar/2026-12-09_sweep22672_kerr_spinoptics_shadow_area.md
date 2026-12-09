# Sweep #22672 — Spinoptics and the effective shadow area of a Kerr black hole (`arXiv:2612.10758`, Cycle #2440)

- **Date:** 2026-12-09
- **Paper:** *Spinoptics and the effective shadow area of a Kerr black hole*, `arXiv:2612.10758` (`Kerr Black Hole Spinoptics & Shadow Asymmetry (gr-qc)`)
- **Contribution:** [#20566 — `contributions/2026-12-09_kerr_spinoptics_shadow_area/NOTE.md`](../contributions/2026-12-09_kerr_spinoptics_shadow_area/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22262` | **Verifier SHA-256:** `2ae98d14d797a882149a8c30f607c09faeb22e2d9f9bf9484741c57308835453`
- **Verification:** **CLEAN PASS** — `python -W error verify_kerr_spinoptics_shadow_area.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KerrSpinopticsShadowArea.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spin-asymmetry envelope, partial-wave weight monotonicity, and weak-coupling inclination checks
- Formalized 20 Init-only Lean 4.36.0 theorems including avg_plus_asym, asym_le_avg, and weight_num_ge_schwarzschild (ALL_ZERO_BAD)
