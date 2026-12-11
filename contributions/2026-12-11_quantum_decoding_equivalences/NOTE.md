# A General Framework for Decoding Equivalences (`arXiv:2612.17210`)

- **Cycle:** `#3561` | **Contrib:** `#27676` | **Sweep:** `#30912`
- **Opportunity ID:** `OPP-2026-12-11-30372`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_decoding_equivalences.py`](./verify_quantum_decoding_equivalences.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=09edd61e828a06110b0b5450e8ffad8d20181fed9c2a433d112e6adb629fbcea`
- **Lean 4.36.0 Module:** [`QuantumDecodingEquivalences.lean`](./QuantumDecodingEquivalences.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CSS chain-homotopy decoding equivalences (thm:HomEquivdistbound, eq:CCringAsSubmodules): cleared error-correction radius |e|*w_c < r*d_A, length-6 CSS H_Z H_X^T = 0 mod 2 checks, and 3-submodule color-code ring R = R^r + R^b + R^g factorization.

- Verified 3 exact-Q homological-QEC suites confirming CSS decoding equivalence radius, mod-2 chain orthogonality, and 3-color subring dimension
- Formalized 20 Init-only Lean 4.36.0 theorems including color_code_ring_dim_factorization, css_orthogonality_mod2_comm, and homotopy_distance_cleared_bound (ALL_ZERO_BAD)
