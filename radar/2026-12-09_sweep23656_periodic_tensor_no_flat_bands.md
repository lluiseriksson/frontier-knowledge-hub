# Sweep #23656 — Absence of flat bands for generic periodic tensors (`arXiv:2612.10563`, Cycle #2535)

- **Date:** 2026-12-09
- **Paper:** *Absence of flat bands for generic periodic tensors*, `arXiv:2612.10563` (`Spectral Theory, Periodic Elliptic Tensors & Bloch Flat-Band Absence (math.AP, math.SP)`)
- **Contribution:** [#21425 — `contributions/2026-12-09_periodic_tensor_no_flat_bands/NOTE.md`](../contributions/2026-12-09_periodic_tensor_no_flat_bands/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23561` | **Verifier SHA-256:** `59ba8805f05ff63bcd73745fee656268a83c6e4cd4ca2ef32f428b0e63121360`
- **Verification:** **CLEAN PASS** — `python -W error verify_periodic_tensor_no_flat_bands.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PeriodicTensorNoFlatBands.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Feynman-Hellmann rational branch, ellipticity preservation, and Bloch spectral shift checks
- Formalized 20 Init-only Lean 4.36.0 theorems including flat_band_perturbation_monotone, ellipticity_gap_pos, and bloch_rayleigh_shift (ALL_ZERO_BAD)
