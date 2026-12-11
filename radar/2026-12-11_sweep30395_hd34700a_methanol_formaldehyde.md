# Sweep #30395 — The Circumbinary Disk of HD 34700A: III. Methanol and formaldehyde line detections (`arXiv:2612.17295`, Cycle #3489)

- **Date:** 2026-12-11
- **Paper:** *The Circumbinary Disk of HD 34700A: III. Methanol and formaldehyde line detections*, `arXiv:2612.17295` (`Earth and Planetary Astrophysics (astro-ph.EP); Astrophysics of Galaxies (astro-ph.GA); Solar and Stellar Astrophysics (astro-ph.SR)`)
- **Contribution:** [#27244 — `contributions/2026-12-11_hd34700a_methanol_formaldehyde/NOTE.md`](../contributions/2026-12-11_hd34700a_methanol_formaldehyde/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30300` | **Verifier SHA-256:** `1ec2a196a131ca295a2672ae4a67fcf881764705133e70ff0fdeac886cdad16e`
- **Verification:** **CLEAN PASS** — `python -W error verify_hd34700a_methanol_formaldehyde.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Hd34700aMethanolFormaldehyde.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q astrochemistry suites confirming 6-line count & [13.4, 13.8] log column density, above-unity [3.6, 6.7] methanol/formaldehyde ratio, and LTE ratio cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including abundance_ratio_above_unity_lower, h2co_log_nt_in_13_to_14, and opt_thin_ratio_cancels_nt (ALL_ZERO_BAD)
