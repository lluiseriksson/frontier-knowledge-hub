# Proofs of the conjectures about the number of pairs of nondecreasing sequences subject to equality-of-zero-multiplicity and equality-of-sum constraints (`arXiv:2612.10191`)

- **Cycle:** `#2661` | **Contrib:** `#21896` | **Sweep:** `#24227`
- **Opportunity ID:** `OPP-2026-12-09-24132`
- **Domain:** `Number Theory & Combinatorics, Integer Sequence Bijections (math.NT, math.CO)`
- **Python Verifier (`-W error`):** [`verify_equality_zero_mult_sequence_bijection.py`](./verify_equality_zero_mult_sequence_bijection.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=49d7e9c16c1543c6939a4a2a3e16856e8696760bc352c82497629b1a96bdeca5`
- **Lean 4.36.0 Module:** [`lean/EqualityZeroMultSequenceBijection.lean`](./lean/EqualityZeroMultSequenceBijection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Theorem 28gh bijection S(n,k) <-> U(n,k), order-reversing sum cancellation (-a_n,...,-a_1,b_1,...,b_n), and closed T(n,1)/T(n,2) polynomials.

- Verified 3 exact-integer exhaustive S(2,2) <-> U(2,2) bijection, closed Ehrhart T(n,2) = C(n+2,2), and Hilbert series checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bijection_zero_sum, bijection_sum_converse, and two_tn2_step (ALL_ZERO_BAD)
