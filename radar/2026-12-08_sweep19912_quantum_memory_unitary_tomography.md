# Sweep #19912 — Quantum Memory Advantage for Nonadaptive Unitary Tomography (`arXiv:2612.11096`, Cycle #1905)

- **Date:** 2026-12-08
- **Paper:** *Quantum Memory Advantage for Nonadaptive Unitary Tomography*, `arXiv:2612.11096` (`Quantum Tomography & Learning Theory (quant-ph)`)
- **Contribution:** [#18416 — `contributions/2026-12-08_quantum_memory_unitary_tomography/NOTE.md`](../contributions/2026-12-08_quantum_memory_unitary_tomography/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19942` | **Verifier SHA-256:** `3ef1508709406c89ce63d20532b1c072bca595a1ed642af9a575d82bf55d5f28`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_memory_unitary_tomography.py` -> `CHECKS=173`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumMemoryUnitaryTomography.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q 2nd-moment Haar Weingarten trace & SWAP contractions, unbiased Choi snapshot trace Tr(X_hat) = d, Gamma_{d,2m} <= 4*Gamma_{d,m}, and crossover bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Choi snapshot trace d((d+1)^2) - (d+2)d^2 = d, Weingarten trace contractions, and memory separation sqrt(d) (ALL_ZERO_BAD)
