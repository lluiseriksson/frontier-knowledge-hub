# Sweep #30912 — A General Framework for Decoding Equivalences (`arXiv:2612.17210`, Cycle #3561)

- **Date:** 2026-12-11
- **Paper:** *A General Framework for Decoding Equivalences*, `arXiv:2612.17210` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27676 — `contributions/2026-12-11_quantum_decoding_equivalences/NOTE.md`](../contributions/2026-12-11_quantum_decoding_equivalences/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30372` | **Verifier SHA-256:** `09edd61e828a06110b0b5450e8ffad8d20181fed9c2a433d112e6adb629fbcea`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_decoding_equivalences.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumDecodingEquivalences.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q homological-QEC suites confirming CSS decoding equivalence radius, mod-2 chain orthogonality, and 3-color subring dimension
- Formalized 20 Init-only Lean 4.36.0 theorems including color_code_ring_dim_factorization, css_orthogonality_mod2_comm, and homotopy_distance_cleared_bound (ALL_ZERO_BAD)
