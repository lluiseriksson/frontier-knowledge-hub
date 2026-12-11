# Quasinormal modes, regularized quasinormal modes and quantum commutators from ordinary FDTD simulations (`arXiv:2612.17266`)

- **Cycle:** `#3512` | **Contrib:** `#27267` | **Sweep:** `#30418`
- **Opportunity ID:** `OPP-2026-12-11-30323`
- **Domain:** `Optics (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_fdtd_quasinormal_quantum_commutators.py`](./verify_fdtd_quasinormal_quantum_commutators.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c82ecc4477ba35661ea9d488a0ca24bd819a3063223aceb66d907cf68d41c06`
- **Lean 4.36.0 Module:** [`FdtdQuasinormalQuantumCommutators.lean`](./FdtdQuasinormalQuantumCommutators.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ordinary FDTD quantized QNM formulation: off-resonance spectral factor A_mu(omega) + 1/2 = omega_mu/(2*(omega_mu-omega)) (eq:Gqnm), 1 + 2*M run scaling (3 total FDTD runs per single mode), L3 Purcell factor agreement within 0.4%, and waveguide beta factor.

- Verified 3 exact-Q QNM-FDTD suites confirming residue normalization f_mu^2 = -2 R_mu/omega_mu, radiative/nonradiative Gram split, and 0.4% L3 Purcell benchmark
- Formalized 20 Init-only Lean 4.36.0 theorems including qnm_spectral_weight_identity, residue_normalization_pos, and waveguide_beta_bounded_one (ALL_ZERO_BAD)
