# Sweep #28377 — Minimum System Strength Assessment via Equivalent Machines at System Strength Nodes: Uniqueness and Conservatism (`arXiv:2612.08652`, Cycle #3251)

- **Date:** 2026-12-10
- **Paper:** *Minimum System Strength Assessment via Equivalent Machines at System Strength Nodes: Uniqueness and Conservatism*, `arXiv:2612.08652` (`Optimization and Control (math.OC)`)
- **Contribution:** [#25506 — `contributions/2026-12-10_system_strength_equiv_machines/NOTE.md`](../contributions/2026-12-10_system_strength_equiv_machines/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28282` | **Verifier SHA-256:** `0635b2e183384abd8df78db6e7c6e248e447a203731ec0cca44dc4700a778a26`
- **Verification:** **CLEAN PASS** — `python -W error verify_system_strength_equiv_machines.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SystemStrengthEquivMachines.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q power-network system-strength suites confirming nodal impedance inversion, strict fault-level monotonicity, and Jacobian determinant 399/400
- Formalized 20 Init-only Lean 4.36.0 theorems including fault_level_sensitivity_nonneg, equivalent_admittance_monotone, and jacobian_diagonal_dominant_det (ALL_ZERO_BAD)
