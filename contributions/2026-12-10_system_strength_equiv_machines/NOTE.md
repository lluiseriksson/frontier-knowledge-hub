# Minimum System Strength Assessment via Equivalent Machines at System Strength Nodes: Uniqueness and Conservatism (`arXiv:2612.08652`)

- **Cycle:** `#3251` | **Contrib:** `#25506` | **Sweep:** `#28377`
- **Opportunity ID:** `OPP-2026-12-10-28282`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_system_strength_equiv_machines.py`](./verify_system_strength_equiv_machines.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0635b2e183384abd8df78db6e7c6e248e447a203731ec0cca44dc4700a778a26`
- **Lean 4.36.0 Module:** [`SystemStrengthEquivMachines.lean`](./SystemStrengthEquivMachines.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact impedance matrix fault levels F_0 = 380, F_1 = 475 from Z(y) = (B + diag(y))^{-1} (eq:fl), admittance monotonicity dF_m/dy_i >= 0 and Jacobian det(J) = 399/400 > 0 (eq:mono, eq:jac), and equivalent machine feasibility (eq:req).

- Verified 3 exact-Q power-network system-strength suites confirming nodal impedance inversion, strict fault-level monotonicity, and Jacobian determinant 399/400
- Formalized 20 Init-only Lean 4.36.0 theorems including fault_level_sensitivity_nonneg, equivalent_admittance_monotone, and jacobian_diagonal_dominant_det (ALL_ZERO_BAD)
