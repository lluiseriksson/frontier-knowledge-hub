# Lagrange's four-square theorem with two prime and two almost prime variables (`arXiv:2612.17112`)

- **Cycle:** `#3603` | **Contrib:** `#27718` | **Sweep:** `#30954`
- **Opportunity ID:** `OPP-2026-12-11-30414`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_lagrange_two_primes_almost_primes.py`](./verify_lagrange_two_primes_almost_primes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=13d26de3353289c9c7e28ee63280d57da8ed758931edd2655373885b26cf4701`
- **Lean 4.36.0 Module:** [`LagrangeTwoPrimesAlmostPrimes.lean`](./LagrangeTwoPrimesAlmostPrimes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies analytic-number-theory sieve geometry for N = p_1^2 + p_2^2 + A^2 + B^2 (N = 4 mod 24, eq:four, eq:modulus, eq:rot, lem:unit-solutions): explicit mod-24 witnesses 52/76/124, Gaussian rotation norm multiplication (c*a+d*b)^2+(c*b+d*a)^2 = (c^2+d^2)*(a^2+b^2)+4*a*b*c*d, and odd-prime square congruence (2k+1)^2 = 1 mod 8.

- Verified 3 exact-Q sieve-NT suites confirming 4-square mod-24 witnesses, exact Gaussian rotation norms, and finite-field unit-solution counts mod 5
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_prime_square_mod_8, gaussian_double_rotation_norm, and gaussian_mul_norm_identity (ALL_ZERO_BAD)
