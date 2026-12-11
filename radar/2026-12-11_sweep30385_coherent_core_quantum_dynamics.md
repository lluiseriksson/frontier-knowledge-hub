# Sweep #30385 — Coherent-core simulation for quantum dynamics (`arXiv:2612.17309`, Cycle #3479)

- **Date:** 2026-12-11
- **Paper:** *Coherent-core simulation for quantum dynamics*, `arXiv:2612.17309` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27234 — `contributions/2026-12-11_coherent_core_quantum_dynamics/NOTE.md`](../contributions/2026-12-11_coherent_core_quantum_dynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30290` | **Verifier SHA-256:** `d6b5ccf72cc7ec45b655deb0a9ddb17bdc841ffb1ec9f2e43b926d3f34efd2f3`
- **Verification:** **CLEAN PASS** — `python -W error verify_coherent_core_quantum_dynamics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoherentCoreQuantumDynamics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-dynamics suites confirming exact 3-factor Mobius subset inversion, tractable-core subtraction identity, and gate projector algebra
- Formalized 20 Init-only Lean 4.36.0 theorems including mobius_third_order_exact, subtraction_ccs_recovers_core, and projector_pair_orthogonal (ALL_ZERO_BAD)
