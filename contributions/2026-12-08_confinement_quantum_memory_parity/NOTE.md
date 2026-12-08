# Confinement-stabilized heralded quantum memory (`arXiv:2612.10881`)

- **Cycle:** `#1948` | **Contrib:** `#18459` | **Sweep:** `#19955`
- **Opportunity ID:** `OPP-2026-12-08-19985`
- **Domain:** `Quantum Error Correction & Gauge Confinement (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_confinement_quantum_memory_parity.py`](./verify_confinement_quantum_memory_parity.py) — `CHECKS=192`, `OVERALL: ALL PASS`, `CERT_SHA256=3040e28d93193c65fc5426822072fc82aae0cc3bbf03834e44175e3ee153e22c`
- **Lean 4.36.0 Module:** [`lean/ConfinementQuantumMemoryParity.lean`](./lean/ConfinementQuantumMemoryParity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes short-range confinement gap ceilings Delta <= 2kh and exact GF(2) logical-Z error parities |Omega| even, |Omega cap (S Delta S')| odd on active pairs.

- Verified 192 exhaustive GF(2) codeword parity evaluations of E_Z and N-independent short-range confinement bounds
- Formalized 20 Init-only Lean 4.36.0 theorems proving active_pair_product_minus_one, z_preserve_two_odd_even, and gap ceilings (ALL_ZERO_BAD)
