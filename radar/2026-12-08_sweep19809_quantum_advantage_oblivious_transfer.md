# Sweep #19809 — Quantum Advantage for All-or-Nothing Oblivious Transfer (`arXiv:2612.11461`, Cycle #1802)

- **Date:** 2026-12-08
- **Paper:** *Quantum Advantage for All-or-Nothing Oblivious Transfer*, `arXiv:2612.11461` (`Quantum Cryptography & Information Theory (quant-ph)`)
- **Contribution:** [#18313 — `contributions/2026-12-08_quantum_advantage_oblivious_transfer/NOTE.md`](../contributions/2026-12-08_quantum_advantage_oblivious_transfer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19839` | **Verifier SHA-256:** `e3a7247564644e85625ed6529f1e59d94c19fad9242666e6f60813af58ab9901`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_advantage_oblivious_transfer.py` -> `CHECKS=24`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumAdvantageObliviousTransfer.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact rational classical-quantum trace-distance additivity, two-party and three-party semi-honest lower bounds, and Holenstein prediction decomposition over Q
- Formalized 20 Init-only Lean 4.36.0 theorems for two/three-party OT error monotonicity, impossibility of zero-error classical OT, and additive protocol composition (ALL_ZERO_BAD)
