# Sweep #19824 — Classical Eavesdroppers Break Public-Key Encryption from Quantum Random Oracles (`arXiv:2612.11454`, Cycle #1817)

- **Date:** 2026-12-08
- **Paper:** *Classical Eavesdroppers Break Public-Key Encryption from Quantum Random Oracles*, `arXiv:2612.11454` (`Quantum Cryptography & Query Complexity (quant-ph)`)
- **Contribution:** [#18328 — `contributions/2026-12-08_classical_eavesdropper_qrom_pke/NOTE.md`](../contributions/2026-12-08_classical_eavesdropper_qrom_pke/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19854` | **Verifier SHA-256:** `02096395002908375e4acecef4d11d64f29d7b63534c7177d09c709de7d28d97`
- **Verification:** **CLEAN PASS** — `python -W error verify_classical_eavesdropper_qrom_pke.py` -> `CHECKS=36`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClassicalEavesdropperQromPke.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact integer Hadamard-phase decryption D_1 W D_0 W |b 0> across 16 Boolean oracle tables, randomized decision tree bias bounds, and transcript entropy caps min(wT, ell)
- Formalized 20 Init-only Lean 4.36.0 theorems for min(wT, ell) transcript entropy monotonicity, involutive diagonal quantum decryption, and error additivity (ALL_ZERO_BAD)
