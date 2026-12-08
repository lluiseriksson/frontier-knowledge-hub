# Sweep #20070 — Arbitrary Wave Compounding for 4D Transcranial Functional Ultrasound Imaging (`arXiv:2612.11589`, Cycle #2063)

- **Date:** 2026-12-08
- **Paper:** *Arbitrary Wave Compounding for 4D Transcranial Functional Ultrasound Imaging*, `arXiv:2612.11589` (`Ultrafast Ultrasound Beamforming & 3D Wave Geometry (physics.med-ph)`)
- **Contribution:** [#18574 — `contributions/2026-12-08_arbitrary_wave_compounding_tof/NOTE.md`](../contributions/2026-12-08_arbitrary_wave_compounding_tof/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20100` | **Verifier SHA-256:** `38029b8859f20db291471a711b2f28558ea0664523f8587ddbf9839595897446`
- **Verification:** **CLEAN PASS** — `python -W error verify_arbitrary_wave_compounding_tof.py` -> `CHECKS=24`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ArbitraryWaveCompoundingTof.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 24 exact-Q 3D array distance symmetries, pairwise Cauchy-Schwarz triangle inequalities, and geometric TOF lower bounds at c=1540 m/s
- Formalized 20 Init-only Lean 4.36.0 theorems including awc_quad_double, awc_triangle_sq1, and sqDist3_symm (ALL_ZERO_BAD)
