# Sweep #19904 — The complexity of classical shadows and minimal quantum cryptography (`arXiv:2612.11168`, Cycle #1897)

- **Date:** 2026-12-08
- **Paper:** *The complexity of classical shadows and minimal quantum cryptography*, `arXiv:2612.11168` (`Quantum Cryptography & Complexity Theory (quant-ph)`)
- **Contribution:** [#18408 — `contributions/2026-12-08_classical_shadows_quantum_crypto/NOTE.md`](../contributions/2026-12-08_classical_shadows_quantum_crypto/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19934` | **Verifier SHA-256:** `2f82c2a9b2da1d05ad7703bb4fe6dc4e386b52df19ea5b38addf97d2a3a6a64f`
- **Verification:** **CLEAN PASS** — `python -W error verify_classical_shadows_quantum_crypto.py` -> `CHECKS=139`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClassicalShadowsQuantumCrypto.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Pythagorean Fuchs-van de Graaf saturation D^2 + F^2 = 1 and 1 - F <= D, shadow sampling 4x eps-halving scaling, and KL separation thresholds 1 - 2^{-n}
- Formalized 20 Init-only Lean 4.36.0 theorems for Fuchs-van de Graaf slack, eps < 1/3 complementary bound 2*den < 3*(den-num), and dyadic 2^n thresholds (ALL_ZERO_BAD)
