# Sweep #20011 — Fingerprints of local-fields in the two-dimensional four-wave mixing spectra of exciton-trion systems (`arXiv:2612.11638`, Cycle #2004)

- **Date:** 2026-12-08
- **Paper:** *Fingerprints of local-fields in the two-dimensional four-wave mixing spectra of exciton-trion systems*, `arXiv:2612.11638` (`Nanophotonics & Condensed Matter Optical Bloch Theory (cond-mat.mes-hall)`)
- **Contribution:** [#18515 — `contributions/2026-12-08_exciton_trion_four_wave_mixing/NOTE.md`](../contributions/2026-12-08_exciton_trion_four_wave_mixing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20041` | **Verifier SHA-256:** `fb2d63cc720c77b3d5043c290edc53f7cdc1009b7d4f6beb2518acbb06232e04`
- **Verification:** **CLEAN PASS** — `python -W error verify_exciton_trion_four_wave_mixing.py` -> `CHECKS=14`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExcitonTrionFourWaveMixing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 14 exact-Q V-type Lindblad population rates, antisymmetric imaginary Rabi drives, and symmetric Hadamard dephasing matrices
- Formalized 20 Init-only Lean 4.36.0 theorems including lindblad_trace_zero, driveIm_antisymm, and cauchyMargin_nonneg (ALL_ZERO_BAD)
