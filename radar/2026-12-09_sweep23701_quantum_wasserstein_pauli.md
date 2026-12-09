# Sweep #23701 — Operator Content of the Quantum Wasserstein Distance Between Neighbouring Many-Body Ground States (`arXiv:2612.10427`, Cycle #2580)

- **Date:** 2026-12-09
- **Paper:** *Operator Content of the Quantum Wasserstein Distance Between Neighbouring Many-Body Ground States*, `arXiv:2612.10427` (`Quantum Many-Body Information, Pauli Operators & Wasserstein Distance (cond-mat.str-el)`)
- **Contribution:** [#21470 — `contributions/2026-12-09_quantum_wasserstein_pauli/NOTE.md`](../contributions/2026-12-09_quantum_wasserstein_pauli/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23606` | **Verifier SHA-256:** `a1dec629be659f8a348feffa3b2c6279013bb211f651fb0eb40ebd53ce79dee5`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_wasserstein_pauli.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumWassersteinPauli.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Pauli orthonormal trace, spectral operator-weight decomposition, and Hubbard particle-hole traceless checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hubbard_particle_hole_traceless, spectral_fraction_slack, and wasserstein_nonneg (ALL_ZERO_BAD)
