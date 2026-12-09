# Sweep #24248 — Finite-volume schemes for the Porous-Medium Equation with non-local pressure (`arXiv:2612.10132`, Cycle #2682)

- **Date:** 2026-12-09
- **Paper:** *Finite-volume schemes for the Porous-Medium Equation with non-local pressure*, `arXiv:2612.10132` (`Numerical Analysis & PDEs, Nonlocal Porous-Medium Finite-Volume Schemes (math.NA, math.AP)`)
- **Contribution:** [#21917 — `contributions/2026-12-09_nonlocal_pme_finite_volume/NOTE.md`](../contributions/2026-12-09_nonlocal_pme_finite_volume/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24153` | **Verifier SHA-256:** `5091d786466a94196c7de33a613c4904d782fc31a8462606176c9e6d0f725b41`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonlocal_pme_finite_volume.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonlocalPmeFiniteVolume.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q finite-volume mass conservation steps, nonnegativity preservation, spectral convex interpolation, and discrete HLS index q = 6
- Formalized 20 Init-only Lean 4.36.0 theorems including conservative_mass_three_cells, spectral_interpolation_between, and flux_antisymmetric (ALL_ZERO_BAD)
