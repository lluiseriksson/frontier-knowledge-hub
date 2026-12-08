# Sweep #18210 — Concolic Error Budgeting for Fault-Tolerant Simulation (`arXiv:2612.09114`, Cycle #1538)

- **Date:** 2026-12-08
- **Paper:** *Concolic End-to-end Error Budgeting for Fault-Tolerant Quantum Hamiltonian Simulation*, `arXiv:2612.09114` (`Quantum Computing / Fault-Tolerant Quantum Simulation & Compilation (quant-ph)`)
- **Contribution:** [#17038 — `contributions/2026-12-08_concolic_quantum_error_budgeting/NOTE.md`](../contributions/2026-12-08_concolic_quantum_error_budgeting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18240` | **Lemma ID:** `LEM-2026-12-08-333316897`
- **Verification:** **CLEAN PASS** — python -W error verify_concolic_quantum_error_budgeting.py -> CHECKS=14/14, OVERALL: ALL PASS; lean -DwarningAsError=true ConcolicQuantumErrorBudgeting.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `e51cdba345583fe074df90a1b666caa3064226a309197235d1da5e497a3a29e5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q[i] verification over Pythagorean SU(2) unitaries of half-diamond spectral bound d_diamond(V, W) <= delta(V, W) and telescoping products
Exact Pauli superposition orthogonality d_diamond(Phi, (1-p)Phi + p(P o Phi)) = p and union-bound remainder 0 <= sum p_i - (1 - prod(1-p_i)) <= (sum p_i)^2
Exact concolic block synthesis error cancellation and observable budget eps_stat + eps_trot + 2*||O||*(eps_syn + eps_magic) <= eps_acc
