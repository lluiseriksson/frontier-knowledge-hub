# Sweep #27786 — Quantum Pseudorandomness of Concatenation-Keyed Permutation-based Functions (`arXiv:2612.09036`, Cycle #3105)

- **Date:** 2026-12-10
- **Paper:** *Quantum Pseudorandomness of Concatenation-Keyed Permutation-based Functions*, `arXiv:2612.09036` (`Cryptography and Security (cs.CR)`)
- **Contribution:** [#24995 — `contributions/2026-12-10_quantum_concat_pseudorandom/NOTE.md`](../contributions/2026-12-10_quantum_concat_pseudorandom/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27691` | **Verifier SHA-256:** `8c2af8a9b969cf1f587deeeec92c316e0c0b8cc4d678d36d7d9fd87e99be679f`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_concat_pseudorandom.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumConcatPseudorandom.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-oracle combinatorics suites confirming uniform M-subset amplitude average M/N, Cauchy-Schwarz advantage gap, and round-trip XOR decoupling mask involution
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy_schwarz_two, mask_involution_bool_xor, and concatenation_domain_pow_add (ALL_ZERO_BAD)
