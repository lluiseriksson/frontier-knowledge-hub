# Sweep #30418 — Quasinormal modes, regularized quasinormal modes and quantum commutators from ordinary FDTD simulations (`arXiv:2612.17266`, Cycle #3512)

- **Date:** 2026-12-11
- **Paper:** *Quasinormal modes, regularized quasinormal modes and quantum commutators from ordinary FDTD simulations*, `arXiv:2612.17266` (`Optics (physics.optics)`)
- **Contribution:** [#27267 — `contributions/2026-12-11_fdtd_quasinormal_quantum_commutators/NOTE.md`](../contributions/2026-12-11_fdtd_quasinormal_quantum_commutators/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30323` | **Verifier SHA-256:** `9c82ecc4477ba35661ea9d488a0ca24bd819a3063223aceb66d907cf68d41c06`
- **Verification:** **CLEAN PASS** — `python -W error verify_fdtd_quasinormal_quantum_commutators.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FdtdQuasinormalQuantumCommutators.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q QNM-FDTD suites confirming residue normalization f_mu^2 = -2 R_mu/omega_mu, radiative/nonradiative Gram split, and 0.4% L3 Purcell benchmark
- Formalized 20 Init-only Lean 4.36.0 theorems including qnm_spectral_weight_identity, residue_normalization_pos, and waveguide_beta_bounded_one (ALL_ZERO_BAD)
