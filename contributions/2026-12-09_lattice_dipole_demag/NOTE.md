# The thermodynamic limit of classical lattice dipoles in an applied field (`arXiv:2612.10503`)

- **Cycle:** `#2554` | **Contrib:** `#21444` | **Sweep:** `#23675`
- **Opportunity ID:** `OPP-2026-12-09-23580`
- **Domain:** `Statistical Mechanics, Lattice Dipoles & Demagnetization Factors (math-ph, cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_lattice_dipole_demag.py`](./verify_lattice_dipole_demag.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=46bb3b107d5063fe5646abd7c7910e3a85b13a21635b6da28d4e138032dbbf58`
- **Lean 4.36.0 Module:** [`lean/LatticeDipoleDemag.lean`](./lean/LatticeDipoleDemag.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies traceless bare dipole tensor Tr(T(z)) = 0, ellipsoid demagnetization sum rule Tr(N_D - I/3) = 0, and nonneg rate function I_{D,E} >= 0.

- Verified 3 exact-Q dipole tensor trace cancellation, triaxial ellipsoid demagnetization sum rule, and variational rate function nonnegativity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dipole_tensor_trace_zero, demag_shifted_trace_zero, and rate_function_nonneg (ALL_ZERO_BAD)
