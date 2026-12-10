# Coset-Based Construction of Zappa-Szep Product and Mealy Automata (`arXiv:2612.08942`)

- **Cycle:** `#3141` | **Contrib:** `#25031` | **Sweep:** `#27822`
- **Opportunity ID:** `OPP-2026-12-10-27727`
- **Domain:** `Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_zappa_szep_cosets.py`](./verify_zappa_szep_cosets.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9b1f9e511f1f0857c664d7978d1428877eaf44449a5ffa4467477df494c0d8ac`
- **Lean 4.36.0 Module:** [`ZappaSzepCosets.lean`](./ZappaSzepCosets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exhaustive Zappa-Szep matched-pair axioms zapax1..zapax6 on S_4 = S_3 >< C_4, mutual non-normality of both factors, and exact product associativity eq:mul.

- Verified 3 exact permutation-group suites confirming unique 24-element coset factorization S_4 = S_3 * C_4, non-trivial left/right actions, and associative multiplication
- Formalized 20 Init-only Lean 4.36.0 theorems including zappa_szep_left_assoc_id, s3_c4_s4_order, and coset_action_orbit_size (ALL_ZERO_BAD)
