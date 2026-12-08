# Quantum Advantage for All-or-Nothing Oblivious Transfer (`arXiv:2612.11461`)

- **Cycle:** `#1802` | **Contrib:** `#18313` | **Sweep:** `#19809`
- **Opportunity ID:** `OPP-2026-12-08-19839`
- **Domain:** `Quantum Cryptography & Information Theory (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_advantage_oblivious_transfer.py`](./verify_quantum_advantage_oblivious_transfer.py) — `CHECKS=24`, `OVERALL: ALL PASS`, `CERT_SHA256=e3a7247564644e85625ed6529f1e59d94c19fad9242666e6f60813af58ab9901`
- **Lean 4.36.0 Module:** [`lean/QuantumAdvantageObliviousTransfer.lean`](./lean/QuantumAdvantageObliviousTransfer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes classical semi-honest lower bounds 2 eps_A + eps_B >= min(p,1-p) and 3-party 2 eps_A + eps_B + 5 eps_C >= min(p,1-p) beaten by quantum Rabin OT.

- Verified exact rational classical-quantum trace-distance additivity, two-party and three-party semi-honest lower bounds, and Holenstein prediction decomposition over Q
- Formalized 20 Init-only Lean 4.36.0 theorems for two/three-party OT error monotonicity, impossibility of zero-error classical OT, and additive protocol composition (ALL_ZERO_BAD)
