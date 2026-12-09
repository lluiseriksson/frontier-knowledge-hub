# Sweep #23715 — Quantum hydrodynamics of excitons in atomic monolayers (`arXiv:2612.10388`, Cycle #2594)

- **Date:** 2026-12-09
- **Paper:** *Quantum hydrodynamics of excitons in atomic monolayers*, `arXiv:2612.10388` (`2D Exciton Hydrodynamics, Bohm Quantum Potential & Wigner Corrections (cond-mat.mes-hall, quant-ph)`)
- **Contribution:** [#21484 — `contributions/2026-12-09_exciton_bohm_quantum_hydro/NOTE.md`](../contributions/2026-12-09_exciton_bohm_quantum_hydro/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23620` | **Verifier SHA-256:** `bfd6014bbebe222c6437b0a5cf74c6957ca8a99007c41009ca1000e0c3a5d7d5`
- **Verification:** **CLEAN PASS** — `python -W error verify_exciton_bohm_quantum_hydro.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExcitonBohmQuantumHydro.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaussian Bohm force balance, cyclic continuity conservation, and O(hbar^2) Wigner factor checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bohm_gaussian_force_exact, cyclic_continuity_div_zero, and wigner_expansion_factor_pos (ALL_ZERO_BAD)
