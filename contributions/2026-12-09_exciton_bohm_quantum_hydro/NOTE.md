# Quantum hydrodynamics of excitons in atomic monolayers (`arXiv:2612.10388`)

- **Cycle:** `#2594` | **Contrib:** `#21484` | **Sweep:** `#23715`
- **Opportunity ID:** `OPP-2026-12-09-23620`
- **Domain:** `2D Exciton Hydrodynamics, Bohm Quantum Potential & Wigner Corrections (cond-mat.mes-hall, quant-ph)`
- **Python Verifier (`-W error`):** [`verify_exciton_bohm_quantum_hydro.py`](./verify_exciton_bohm_quantum_hydro.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bfd6014bbebe222c6437b0a5cf74c6957ca8a99007c41009ca1000e0c3a5d7d5`
- **Lean 4.36.0 Module:** [`lean/ExcitonBohmQuantumHydro.lean`](./lean/ExcitonBohmQuantumHydro.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Bohm pressure-force identity d_x P^Q = (n/m) d_x V_Q = -4/3 (hbar^2 a^2 x n / m^2), cyclic continuity divergence zero, and Wigner O(hbar^2).

- Verified 3 exact-Q Gaussian Bohm force balance, cyclic continuity conservation, and O(hbar^2) Wigner factor checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bohm_gaussian_force_exact, cyclic_continuity_div_zero, and wigner_expansion_factor_pos (ALL_ZERO_BAD)
