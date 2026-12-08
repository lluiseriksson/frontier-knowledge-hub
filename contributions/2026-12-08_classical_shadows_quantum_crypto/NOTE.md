# The complexity of classical shadows and minimal quantum cryptography (`arXiv:2612.11168`)

- **Cycle:** `#1897` | **Contrib:** `#18408` | **Sweep:** `#19904`
- **Opportunity ID:** `OPP-2026-12-08-19934`
- **Domain:** `Quantum Cryptography & Complexity Theory (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_classical_shadows_quantum_crypto.py`](./verify_classical_shadows_quantum_crypto.py) — `CHECKS=139`, `OVERALL: ALL PASS`, `CERT_SHA256=2f82c2a9b2da1d05ad7703bb4fe6dc4e386b52df19ea5b38addf97d2a3a6a64f`
- **Lean 4.36.0 Module:** [`lean/ClassicalShadowsQuantumCrypto.lean`](./lean/ClassicalShadowsQuantumCrypto.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Tightly characterizes infinitely-often EFI pairs and one-way puzzles via classical-shadow complexity O(log(1/delta)/eps^2), KL separation thresholds a < 1 - 2^{-n}, and GapK[Hbar] average-case hardness.

- Verified exact Q Pythagorean Fuchs-van de Graaf saturation D^2 + F^2 = 1 and 1 - F <= D, shadow sampling 4x eps-halving scaling, and KL separation thresholds 1 - 2^{-n}
- Formalized 20 Init-only Lean 4.36.0 theorems for Fuchs-van de Graaf slack, eps < 1/3 complementary bound 2*den < 3*(den-num), and dyadic 2^n thresholds (ALL_ZERO_BAD)
