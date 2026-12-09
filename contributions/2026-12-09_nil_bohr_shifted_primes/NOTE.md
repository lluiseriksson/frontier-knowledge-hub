# Quantitative polynomial Szemeredi theorems along shifted primes with nil-Bohr restrictions (`arXiv:2612.10726`)

- **Cycle:** `#2457` | **Contrib:** `#20962` | **Sweep:** `#23133`
- **Opportunity ID:** `OPP-2026-12-09-22659`
- **Domain:** `Additive Number Theory & Nil-Bohr Shifted Primes (math.NT, math.CO, math.DS)`
- **Python Verifier (`-W error`):** [`verify_nil_bohr_shifted_primes.py`](./verify_nil_bohr_shifted_primes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e030a0e158605929df7d101e9101536e9c50274c8ecd5abd52c58476e0565e97`
- **Lean 4.36.0 Module:** [`lean/NilBohrShiftedPrimes.lean`](./lean/NilBohrShiftedPrimes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies strict polynomial degree ordering, exact torus Bohr-congruence equivalence p === 1 (mod q), and quadratic second-difference descent.

- Verified 3 exact-Q polynomial degree hierarchy, shifted-prime Bohr residue equivalence, and residue-class partition density checks
- Formalized 20 Init-only Lean 4.36.0 theorems including quad_first_diff_linear, quad_second_diff_const, and shifted_prime_step_scale (ALL_ZERO_BAD)
