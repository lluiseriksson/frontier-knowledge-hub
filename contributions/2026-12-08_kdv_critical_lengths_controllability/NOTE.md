# Obstructions to local null controllability of the KdV equation at all critical lengths (`arXiv:2612.11055`)

- **Cycle:** `#1915` | **Contrib:** `#18426` | **Sweep:** `#19922`
- **Opportunity ID:** `OPP-2026-12-08-19952`
- **Domain:** `Control PDEs & Eisenstein Arithmetic (math.AP)`
- **Python Verifier (`-W error`):** [`verify_kdv_critical_lengths_controllability.py`](./verify_kdv_critical_lengths_controllability.py) — `CHECKS=255`, `OVERALL: ALL PASS`, `CERT_SHA256=45e0a116339d9ae81cabed38c4da7441db1d548c6fc2591e6a00dd2b473af3bd`
- **Lean 4.36.0 Module:** [`lean/KdvCriticalLengthsControllability.lean`](./lean/KdvCriticalLengthsControllability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Shows KdV fails local small-time null controllability at every critical length via Eisenstein-norm quadratic obstructions k^2 + k l + l^2 = q and cubic resonance cancellation.

- Verified 255 exact integer/Fraction checks covering chi_3 Eisenstein divisor counts, resonant length classes, and exact Fraction envelope separation above 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems for Eisenstein norm bounds, discriminant factors, and bilinear KdV cancellation (ALL_ZERO_BAD)
