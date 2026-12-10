# Quantum Pseudorandomness of Concatenation-Keyed Permutation-based Functions (`arXiv:2612.09036`)

- **Cycle:** `#3105` | **Contrib:** `#24995` | **Sweep:** `#27786`
- **Opportunity ID:** `OPP-2026-12-10-27691`
- **Domain:** `Cryptography and Security (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_quantum_concat_pseudorandom.py`](./verify_quantum_concat_pseudorandom.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8c2af8a9b969cf1f587deeeec92c316e0c0b8cc4d678d36d7d9fd87e99be679f`
- **Lean 4.36.0 Module:** [`QuantumConcatPseudorandom.lean`](./QuantumConcatPseudorandom.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies compressed permutation oracle marked-set average (M/N) eq:owth-avg, Cauchy-Schwarz O2H bound eq:bad-cond, and XOR involution symmetry eq:sym-lambda.

- Verified 3 exact-Q quantum-oracle combinatorics suites confirming uniform M-subset amplitude average M/N, Cauchy-Schwarz advantage gap, and round-trip XOR decoupling mask involution
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_two, mask_involution_bool_xor, and concatenation_domain_pow_add (ALL_ZERO_BAD)
