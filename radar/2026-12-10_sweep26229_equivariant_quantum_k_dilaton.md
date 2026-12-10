# Sweep #26229 — Permutation-equivariant String and Dilaton equations in quantum K-theory (`arXiv:2612.09614`, Cycle #2883)

- **Date:** 2026-12-10
- **Paper:** *Permutation-equivariant String and Dilaton equations in quantum K-theory*, `arXiv:2612.09614` (`Algebraic Geometry & Equivariant K-Theory, Quantum K-Theory (math.AG)`)
- **Contribution:** [#23648 — `contributions/2026-12-10_equivariant_quantum_k_dilaton/NOTE.md`](../contributions/2026-12-10_equivariant_quantum_k_dilaton/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26134` | **Verifier SHA-256:** `02638b3c3602166e9c6a40f68e40ed06b3405309a2580453e884482af0d83f38`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_k_string_dilaton.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumKTheoryStringDilaton.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact formal power-series & set-partition suites covering P_n(q) Euler series, cycle-index sum n! across Bell(0..4)=[1,1,2,5,15], and Mobius delta_{n,1} cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including pn_denom_n4_half, mobius_gluing_cancel_n4, and bell_counts_0_4 (ALL_ZERO_BAD)
