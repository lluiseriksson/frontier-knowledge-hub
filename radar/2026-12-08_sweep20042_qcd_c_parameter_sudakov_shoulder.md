# Sweep #20042 — The C-parameter at high precision in QCD: from the two-jet region to the Sudakov shoulder (`arXiv:2612.11520`, Cycle #2035)

- **Date:** 2026-12-08
- **Paper:** *The C-parameter at high precision in QCD: from the two-jet region to the Sudakov shoulder*, `arXiv:2612.11520` (`Perturbative QCD & Event Shapes (hep-ph)`)
- **Contribution:** [#18546 — `contributions/2026-12-08_qcd_c_parameter_sudakov_shoulder/NOTE.md`](../contributions/2026-12-08_qcd_c_parameter_sudakov_shoulder/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20072` | **Verifier SHA-256:** `5988a632cdc226f381540dd11420d8dc49072f9e07118e7bd12d00bafcd8eaa7`
- **Verification:** **CLEAN PASS** — `python -W error verify_qcd_c_parameter_sudakov_shoulder.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QcdCParameterSudakovShoulder.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q null-parton Minkowski C-parameter evaluations, Dalitz identities, Pythagorean 3-4-5 / 7-24-25 planar events, and isotropic C=1
- Formalized 20 Init-only Lean 4.36.0 theorems including minkDot_symm, pyth_7_24_25_null, and dalitzCNum_nonneg (ALL_ZERO_BAD)
