# Sweep #20035 — Low-overhead quantum memories with higher-weight stabilizers (`arXiv:2612.11714`, Cycle #2028)

- **Date:** 2026-12-08
- **Paper:** *Low-overhead quantum memories with higher-weight stabilizers*, `arXiv:2612.11714` (`Quantum LDPC Codes & Abelian Shift Algebra (quant-ph)`)
- **Contribution:** [#18539 — `contributions/2026-12-08_higher_weight_quantum_memory_even_distance/NOTE.md`](../contributions/2026-12-08_higher_weight_quantum_memory_even_distance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20065` | **Verifier SHA-256:** `6433ca3736dfbc0383442fd0de631f601d20de44fedb1bf1e973bcb674720b0f`
- **Verification:** **CLEAN PASS** — `python -W error verify_higher_weight_quantum_memory_even_distance.py` -> `CHECKS=50`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HigherWeightQuantumMemoryEvenDistance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 50 exact F_2 shift-matrix commutations, CSS orthogonalities, all-ones check-row spans, and nullspace even Hamming-weight parities
- Formalized 20 Init-only Lean 4.36.0 theorems including f2_odd_plus_odd_even, css_commute_two_terms, and physical_qubit_weight_even (ALL_ZERO_BAD)
