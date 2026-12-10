# A Classification of Simple Congruences for Modular and Mock Modular Forms of Weights 1/2 and 3/2 (`arXiv:2612.08983`)

- **Cycle:** `#3129` | **Contrib:** `#25019` | **Sweep:** `#27810`
- **Opportunity ID:** `OPP-2026-12-10-27715`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_mock_modular_congruences.py`](./verify_mock_modular_congruences.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4eb6bbf62d2b90baa099f245a52404d94d7e8a350e77ac1dfa373bb4e44b5c2b`
- **Lean 4.36.0 Module:** [`MockModularCongruences.lean`](./MockModularCongruences.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Ramanujan mock theta omega(q) parity congruence a_omega(2n+1) == 0 (mod 2) corollary_ramanujan up to q^35, p^2+p Hecke coset determinants, and mod 5/7/11 partition congruences.

- Verified 3 exact q-series & modular arithmetic suites confirming a_omega(2n+1) evenness for n <= 35, Hecke operator p^2 determinant cosets, and Euler pentagonal partition congruences
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_modulus_square_parity, hecke_coset_count_sum, and ramanujan_five_progression_step (ALL_ZERO_BAD)
