# Operator Content of the Quantum Wasserstein Distance Between Neighbouring Many-Body Ground States (`arXiv:2612.10427`)

- **Cycle:** `#2580` | **Contrib:** `#21470` | **Sweep:** `#23701`
- **Opportunity ID:** `OPP-2026-12-09-23606`
- **Domain:** `Quantum Many-Body Information, Pauli Operators & Wasserstein Distance (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_quantum_wasserstein_pauli.py`](./verify_quantum_wasserstein_pauli.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a1dec629be659f8a348feffa3b2c6279013bb211f651fb0eb40ebd53ce79dee5`
- **Lean 4.36.0 Module:** [`lean/QuantumWassersteinPauli.lean`](./lean/QuantumWassersteinPauli.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2-qubit Pauli basis trace orthonormality, spectral operator-weight normalization sum q_k = 1, and traceless Hubbard particle-hole term.

- Verified 3 exact-Q Pauli orthonormal trace, spectral operator-weight decomposition, and Hubbard particle-hole traceless checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hubbard_particle_hole_traceless, spectral_fraction_slack, and wasserstein_nonneg (ALL_ZERO_BAD)
