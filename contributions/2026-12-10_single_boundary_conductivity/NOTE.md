# Identifying Piecewise Polynomial Conductivities with a Single Boundary Measurement (`arXiv:2612.09272`)

- **Cycle:** `#3024` | **Contrib:** `#24539` | **Sweep:** `#27260`
- **Opportunity ID:** `OPP-2026-12-10-27165`
- **Domain:** `Analysis of PDEs & Inverse Problems (math.AP)`
- **Python Verifier (`-W error`):** [`verify_single_boundary_cond.py`](./verify_single_boundary_cond.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=31b284c6045607dee06ec13466b9e1d597f0d5f71ccf501967e55d6da2865976`
- **Lean 4.36.0 Module:** [`SingleBoundaryConductivity.lean`](./SingleBoundaryConductivity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Dirichlet-to-Neumann Schur complement symmetry, kernel Lambda*1=0, and conductivity monotonicity, operator coercivity commutator identity A(z)(phi(z) - phi(z')) = (A(z)phi(z) - A(z')phi(z')) + (A(z') - A(z))phi(z'), and discrete Holder energy bounds eq:holder.

- Verified 3 exact-Q Schur-complement suites over 4-node resistor graphs, coercivity operator commutators, and DtN boundary quadratic differences
- Formalized 20 Init-only Lean 4.36.0 theorems including coercivity_commutator_id, coercivity_boundary_rhs, and dtn_energy_monotone (ALL_ZERO_BAD)
