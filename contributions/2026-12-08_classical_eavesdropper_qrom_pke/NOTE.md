# Classical Eavesdroppers Break Public-Key Encryption from Quantum Random Oracles (`arXiv:2612.11454`)

- **Cycle:** `#1817` | **Contrib:** `#18328` | **Sweep:** `#19824`
- **Opportunity ID:** `OPP-2026-12-08-19854`
- **Domain:** `Quantum Cryptography & Query Complexity (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_classical_eavesdropper_qrom_pke.py`](./verify_classical_eavesdropper_qrom_pke.py) — `CHECKS=36`, `OVERALL: ALL PASS`, `CERT_SHA256=02096395002908375e4acecef4d11d64f29d7b63534c7177d09c709de7d28d97`
- **Lean 4.36.0 Module:** [`lean/ClassicalEavesdropperQromPke.lean`](./lean/ClassicalEavesdropperQromPke.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Shows classical eavesdroppers break classical-key PKE from quantum random oracles with error <= eps_F + delta while pure quantum ciphertexts D_1 W D_0 W |b 0^{m-1}> resist classical queries.

- Verified exact integer Hadamard-phase decryption D_1 W D_0 W |b 0> across 16 Boolean oracle tables, randomized decision tree bias bounds, and transcript entropy caps min(wT, ell)
- Formalized 20 Init-only Lean 4.36.0 theorems for min(wT, ell) transcript entropy monotonicity, involutive diagonal quantum decryption, and error additivity (ALL_ZERO_BAD)
