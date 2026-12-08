# Sweep #19922 — Obstructions to local null controllability of the KdV equation at all critical lengths (`arXiv:2612.11055`, Cycle #1915)

- **Date:** 2026-12-08
- **Paper:** *Obstructions to local null controllability of the KdV equation at all critical lengths*, `arXiv:2612.11055` (`Control PDEs & Eisenstein Arithmetic (math.AP)`)
- **Contribution:** [#18426 — `contributions/2026-12-08_kdv_critical_lengths_controllability/NOTE.md`](../contributions/2026-12-08_kdv_critical_lengths_controllability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19952` | **Verifier SHA-256:** `45e0a116339d9ae81cabed38c4da7441db1d548c6fc2591e6a00dd2b473af3bd`
- **Verification:** **CLEAN PASS** — `python -W error verify_kdv_critical_lengths_controllability.py` -> `CHECKS=255`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KdvCriticalLengthsControllability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 255 exact integer/Fraction checks covering chi_3 Eisenstein divisor counts, resonant length classes, and exact Fraction envelope separation above 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems for Eisenstein norm bounds, discriminant factors, and bilinear KdV cancellation (ALL_ZERO_BAD)
