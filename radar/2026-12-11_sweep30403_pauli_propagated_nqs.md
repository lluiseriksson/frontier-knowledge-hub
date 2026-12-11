# Sweep #30403 — Sampling Pauli-Propagated Operators with Neural Quantum States: Real-Time Correlations and Excitation Spectra of 2D Quantum Magnets (`arXiv:2612.17286`, Cycle #3497)

- **Date:** 2026-12-11
- **Paper:** *Sampling Pauli-Propagated Operators with Neural Quantum States: Real-Time Correlations and Excitation Spectra of 2D Quantum Magnets*, `arXiv:2612.17286` (`Quantum Physics (quant-ph); Strongly Correlated Electrons (cond-mat.str-el); High Energy Physics - Lattice (hep-lat)`)
- **Contribution:** [#27252 — `contributions/2026-12-11_pauli_propagated_nqs/NOTE.md`](../contributions/2026-12-11_pauli_propagated_nqs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30308` | **Verifier SHA-256:** `a3a10520700d338a6a36add82a9e3d40659d9f27dc4d04e75e8461b5f2bd2056`
- **Verification:** **CLEAN PASS** — `python -W error verify_pauli_propagated_nqs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PauliPropagatedNqs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q PP-NQS suites confirming spin-1/2 factor-4 Heisenberg eigenvalues, variance <= 1 bound, and exact RBM hyperbolic ratio identity (eq:rho)
- Formalized 20 Init-only Lean 4.36.0 theorems including pauli_rotation_weight_conserved, estimator_variance_upper_one, and rbm_hidden_flip_doubling (ALL_ZERO_BAD)
