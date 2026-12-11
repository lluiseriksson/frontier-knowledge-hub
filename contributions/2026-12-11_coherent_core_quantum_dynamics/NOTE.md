# Coherent-core simulation for quantum dynamics (`arXiv:2612.17309`)

- **Cycle:** `#3479` | **Contrib:** `#27234` | **Sweep:** `#30385`
- **Opportunity ID:** `OPP-2026-12-11-30290`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_coherent_core_quantum_dynamics.py`](./verify_coherent_core_quantum_dynamics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d6b5ccf72cc7ec45b655deb0a9ddb17bdc841ffb1ec9f2e43b926d3f34efd2f3`
- **Lean 4.36.0 Module:** [`CoherentCoreQuantumDynamics.lean`](./CoherentCoreQuantumDynamics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Mobius subset inclusion-exclusion expansion eq:mobius/eq:correction-order over all 8 subsets of {X, Y, Z}, coherent-core subtraction identity eq:subtraction, and conditional-gate orthogonal projection sum P_B^+ + P_B^- = I (eq:conditional-gate).

- Verified 3 exact-Q quantum-dynamics suites confirming exact 3-factor Mobius subset inversion, tractable-core subtraction identity, and gate projector algebra
- Formalized 20 Init-only Lean 4.36.0 theorems including mobius_third_order_exact, subtraction_ccs_recovers_core, and projector_pair_orthogonal (ALL_ZERO_BAD)
