# Sweep #30954 — Lagrange's four-square theorem with two prime and two almost prime variables (`arXiv:2612.17112`, Cycle #3603)

- **Date:** 2026-12-11
- **Paper:** *Lagrange's four-square theorem with two prime and two almost prime variables*, `arXiv:2612.17112` (`Number Theory (math.NT)`)
- **Contribution:** [#27718 — `contributions/2026-12-11_lagrange_two_primes_almost_primes/NOTE.md`](../contributions/2026-12-11_lagrange_two_primes_almost_primes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30414` | **Verifier SHA-256:** `13d26de3353289c9c7e28ee63280d57da8ed758931edd2655373885b26cf4701`
- **Verification:** **CLEAN PASS** — `python -W error verify_lagrange_two_primes_almost_primes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LagrangeTwoPrimesAlmostPrimes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sieve-NT suites confirming 4-square mod-24 witnesses, exact Gaussian rotation norms, and finite-field unit-solution counts mod 5
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_prime_square_mod_8, gaussian_double_rotation_norm, and gaussian_mul_norm_identity (ALL_ZERO_BAD)
