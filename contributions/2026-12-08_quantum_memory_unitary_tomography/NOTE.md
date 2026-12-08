# Quantum Memory Advantage for Nonadaptive Unitary Tomography (`arXiv:2612.11096`)

- **Cycle:** `#1905` | **Contrib:** `#18416` | **Sweep:** `#19912`
- **Opportunity ID:** `OPP-2026-12-08-19942`
- **Domain:** `Quantum Tomography & Learning Theory (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_memory_unitary_tomography.py`](./verify_quantum_memory_unitary_tomography.py) — `CHECKS=173`, `OVERALL: ALL PASS`, `CERT_SHA256=3ef1508709406c89ce63d20532b1c072bca595a1ed642af9a575d82bf55d5f28`
- **Lean 4.36.0 Module:** [`lean/QuantumMemoryUnitaryTomography.lean`](./lean/QuantumMemoryUnitaryTomography.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves tight nonadaptive ancilla-free sample complexity min(d^2/eps^2, d^{5/2}/eps) vs O(d^2/eps) sequential quantum-memory unitary learning using Weingarten calculus and unbiased Choi snapshots.

- Verified exact Q 2nd-moment Haar Weingarten trace & SWAP contractions, unbiased Choi snapshot trace Tr(X_hat) = d, Gamma_{d,2m} <= 4*Gamma_{d,m}, and crossover bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Choi snapshot trace d((d+1)^2) - (d+2)d^2 = d, Weingarten trace contractions, and memory separation sqrt(d) (ALL_ZERO_BAD)
