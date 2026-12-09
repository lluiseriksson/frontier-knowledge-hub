# Sweep #23133 — Quantitative polynomial Szemeredi theorems along shifted primes with nil-Bohr restrictions (`arXiv:2612.10726`, Cycle #2457)

- **Date:** 2026-12-09
- **Paper:** *Quantitative polynomial Szemeredi theorems along shifted primes with nil-Bohr restrictions*, `arXiv:2612.10726` (`Additive Number Theory & Nil-Bohr Shifted Primes (math.NT, math.CO, math.DS)`)
- **Contribution:** [#20962 — `contributions/2026-12-09_nil_bohr_shifted_primes/NOTE.md`](../contributions/2026-12-09_nil_bohr_shifted_primes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22659` | **Verifier SHA-256:** `e030a0e158605929df7d101e9101536e9c50274c8ecd5abd52c58476e0565e97`
- **Verification:** **CLEAN PASS** — `python -W error verify_nil_bohr_shifted_primes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NilBohrShiftedPrimes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q polynomial degree hierarchy, shifted-prime Bohr residue equivalence, and residue-class partition density checks
- Formalized 20 Init-only Lean 4.36.0 theorems including quad_first_diff_linear, quad_second_diff_const, and shifted_prime_step_scale (ALL_ZERO_BAD)
