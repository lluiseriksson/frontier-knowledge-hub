# Sweep #30400 — Edge-mediated quantum state transfer in Su-Schrieffer-Heeger chains: Resonance, scalability, and disorder compensation (`arXiv:2612.17290`, Cycle #3494)

- **Date:** 2026-12-11
- **Paper:** *Edge-mediated quantum state transfer in Su-Schrieffer-Heeger chains: Resonance, scalability, and disorder compensation*, `arXiv:2612.17290` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27249 — `contributions/2026-12-11_ssh_edge_quantum_transfer/NOTE.md`](../contributions/2026-12-11_ssh_edge_quantum_transfer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30305` | **Verifier SHA-256:** `f23dc2449a144de782faa366ef7ef9276604432209771bdd520f48197b0ff03b`
- **Verification:** **CLEAN PASS** — `python -W error verify_ssh_edge_quantum_transfer.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SshEdgeQuantumTransfer.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SSH quantum-transfer suites confirming 4-state subspace PST scaling O(v^{-2 - 4/N}), exact density-matrix fidelity bounds, and >1000x disorder compensation
- Formalized 20 Init-only Lean 4.36.0 theorems including avg_fidelity_monotone, n4_infidelity_cubic_doubling, and ssh_threshold_two_over_n_equiv (ALL_ZERO_BAD)
