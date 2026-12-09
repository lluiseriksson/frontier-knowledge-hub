# Sweep #23702 — Enhanced dissipation of the sheared magnetic field for the two-dimensional MHD equations (`arXiv:2612.10426`, Cycle #2581)

- **Date:** 2026-12-09
- **Paper:** *Enhanced dissipation of the sheared magnetic field for the two-dimensional MHD equations*, `arXiv:2612.10426` (`Magnetohydrodynamics, Enhanced Dissipation & Sheared Magnetic Fields (math.AP)`)
- **Contribution:** [#21471 — `contributions/2026-12-09_sheared_mhd_enhanced_diss/NOTE.md`](../contributions/2026-12-09_sheared_mhd_enhanced_diss/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23607` | **Verifier SHA-256:** `b0bc275f2f77a5fe21d25015ae1e142a1c850b751360ddaca05270cfc0c14698`
- **Verification:** **CLEAN PASS** — `python -W error verify_sheared_mhd_enhanced_diss.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShearedMhdEnhancedDiss.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q parallel Lorentz cancellation, Fourier torus Pythagoras, and Sobolev index threshold checks
- Formalized 20 Init-only Lean 4.36.0 theorems including parallel_lorentz_exchange_zero, mhd_energy_nonneg, and enhanced_diss_nonpos (ALL_ZERO_BAD)
