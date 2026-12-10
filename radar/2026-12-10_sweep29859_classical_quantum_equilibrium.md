# Sweep #29859 — Classical algorithms for quantum many-body systems in equilibrium (`arXiv:2612.15446`, Cycle #3398)

- **Date:** 2026-12-10
- **Paper:** *Classical algorithms for quantum many-body systems in equilibrium*, `arXiv:2612.15446` (`Quantum Physics (quant-ph); Strongly Correlated Electrons (cond-mat.str-el)`)
- **Contribution:** [#26768 — `contributions/2026-12-10_classical_quantum_equilibrium/NOTE.md`](../contributions/2026-12-10_classical_quantum_equilibrium/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29764` | **Verifier SHA-256:** `22910000495c0f4ba101a5eacfc53b2dfe0d13cd0b290c4926d35b59fdd7f70e`
- **Verification:** **CLEAN PASS** — `python -W error verify_classical_quantum_equilibrium.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClassicalQuantumEquilibrium.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum equilibrium tensor-contraction suites confirming signed crossing deltas, PSD Gram trace positivity, and convex normalized Hamiltonian norm bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including gram_trace_psd_nonneg, signed_crossing_anti_pair, and weyl_eigenvalue_perturbation (ALL_ZERO_BAD)
