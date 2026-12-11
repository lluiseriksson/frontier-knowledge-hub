# Sampling Pauli-Propagated Operators with Neural Quantum States: Real-Time Correlations and Excitation Spectra of 2D Quantum Magnets (`arXiv:2612.17286`)

- **Cycle:** `#3497` | **Contrib:** `#27252` | **Sweep:** `#30403`
- **Opportunity ID:** `OPP-2026-12-11-30308`
- **Domain:** `Quantum Physics (quant-ph); Strongly Correlated Electrons (cond-mat.str-el); High Energy Physics - Lattice (hep-lat)`
- **Python Verifier (`-W error`):** [`verify_pauli_propagated_nqs.py`](./verify_pauli_propagated_nqs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a3a10520700d338a6a36add82a9e3d40659d9f27dc4d04e75e8461b5f2bd2056`
- **Lean 4.36.0 Module:** [`PauliPropagatedNqs.lean`](./PauliPropagatedNqs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PP-NQS Pauli rotation L2 conservation, bounded per-sample estimator variance Var[K_j] <= 1 - |C_j(t)|^2 <= 1 independent of Pauli string count, exact RBM hyperbolic ratio cosh(theta+d)/cosh(theta) = rho*e^d + (1-rho)*e^{-d}, and 900/100/36-spin benchmarks.

- Verified 3 exact-Q PP-NQS suites confirming spin-1/2 factor-4 Heisenberg eigenvalues, variance <= 1 bound, and exact RBM hyperbolic ratio identity (eq:rho)
- Formalized 20 Init-only Lean 4.36.0 theorems including pauli_rotation_weight_conserved, estimator_variance_upper_one, and rbm_hidden_flip_doubling (ALL_ZERO_BAD)
