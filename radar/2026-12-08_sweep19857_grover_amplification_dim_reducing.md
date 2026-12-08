# Sweep #19857 — State preparation by Grover-type amplification in dimension-reducing Hilbert spaces (`arXiv:2612.11332`, Cycle #1850)

- **Date:** 2026-12-08
- **Paper:** *State preparation by Grover-type amplification in dimension-reducing Hilbert spaces*, `arXiv:2612.11332` (`Quantum Algorithms & Amplitude Amplification (quant-ph)`)
- **Contribution:** [#18361 — `contributions/2026-12-08_grover_amplification_dim_reducing/NOTE.md`](../contributions/2026-12-08_grover_amplification_dim_reducing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19887` | **Verifier SHA-256:** `25b9e32b22f9a164c67b416dd91803d4aad9ff0adb852c0c7396c27d7161ffc8`
- **Verification:** **CLEAN PASS** — `python -W error verify_grover_amplification_dim_reducing.py` -> `CHECKS=92`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GroverAmplificationDimReducing.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Pythagorean SO(2) Grover iterations, double-angle phase advance, amplitude upper bound (2m+1) sin theta_k, and closed phase-tuning interval feasibility
- Formalized 20 Init-only Lean 4.36.0 theorems for suffix gate bounds, Pythagorean unit-circle norms, SO(2) norm preservation, and tuning interval midpoints (ALL_ZERO_BAD)
