# Low-overhead quantum memories with higher-weight stabilizers (`arXiv:2612.11714`)

- **Cycle:** `#2028` | **Contrib:** `#18539` | **Sweep:** `#20035`
- **Opportunity ID:** `OPP-2026-12-08-20065`
- **Domain:** `Quantum LDPC Codes & Abelian Shift Algebra (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_higher_weight_quantum_memory_even_distance.py`](./verify_higher_weight_quantum_memory_even_distance.py) — `CHECKS=50`, `OVERALL: ALL PASS`, `CERT_SHA256=6433ca3736dfbc0383442fd0de631f601d20de44fedb1bf1e973bcb674720b0f`
- **Lean 4.36.0 Module:** [`lean/HigherWeightQuantumMemoryEvenDistance.lean`](./lean/HigherWeightQuantumMemoryEvenDistance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies F_2 shift commutation H_X H_Z^T = 0 on twisted torus quotients Z^2/<(l,s),(0,m)> and Even Distance Theorem forcing even Hamming weight in ker H_X, ker H_Z.

- Verified 50 exact F_2 shift-matrix commutations, CSS orthogonalities, all-ones check-row spans, and nullspace even Hamming-weight parities
- Formalized 20 Init-only Lean 4.36.0 theorems including f2_odd_plus_odd_even, css_commute_two_terms, and physical_qubit_weight_even (ALL_ZERO_BAD)
