# Sweep #27260 — Identifying Piecewise Polynomial Conductivities with a Single Boundary Measurement (`arXiv:2612.09272`, Cycle #3024)

- **Date:** 2026-12-10
- **Paper:** *Identifying Piecewise Polynomial Conductivities with a Single Boundary Measurement*, `arXiv:2612.09272` (`Analysis of PDEs & Inverse Problems (math.AP)`)
- **Contribution:** [#24539 — `contributions/2026-12-10_single_boundary_conductivity/NOTE.md`](../contributions/2026-12-10_single_boundary_conductivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27165` | **Verifier SHA-256:** `31b284c6045607dee06ec13466b9e1d597f0d5f71ccf501967e55d6da2865976`
- **Verification:** **CLEAN PASS** — `python -W error verify_single_boundary_cond.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SingleBoundaryConductivity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Schur-complement suites over 4-node resistor graphs, coercivity operator commutators, and DtN boundary quadratic differences
- Formalized 20 Init-only Lean 4.36.0 theorems including coercivity_commutator_id, coercivity_boundary_rhs, and dtn_energy_monotone (ALL_ZERO_BAD)
