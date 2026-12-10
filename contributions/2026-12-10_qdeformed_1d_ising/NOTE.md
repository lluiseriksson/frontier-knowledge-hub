# A q-deformed Hamiltonian for the one-dimensional Ising model (`arXiv:2612.08472`)

- **Cycle:** `#3299` | **Contrib:** `#25884` | **Sweep:** `#28870`
- **Opportunity ID:** `OPP-2026-12-10-28775`
- **Domain:** `Mathematical Physics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_qdeformed_1d_ising.py`](./verify_qdeformed_1d_ising.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=01e8fc88ad76e13c78c33775ca27202229c1ac54443939b90b3b185f7095a56c`
- **Lean 4.36.0 Module:** [`Qdeformed1dIsing.lean`](./Qdeformed1dIsing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 1D periodic Ising Hamiltonian pair-splitting identity (eq:ising, eq:local), Tsallis q-addition oplus_q associative-commutative group laws and character homomorphism 1 + (1-q)(x oplus_q y) = 9/8 (eq:qsum), and transfer matrix trace=4, det=15/4 eigenvalues [5/2, 3/2] (eq:ordinaryT).

- Verified 3 exact-Q statistical-mechanics suites confirming periodic Ising local splitting, exact Tsallis oplus_q abelian group homomorphism 9/8, and transfer eigenvalues
- Formalized 20 Init-only Lean 4.36.0 theorems including q_add_homomorphism, q_add_associative, and transfer_matrix_det_pos (ALL_ZERO_BAD)
