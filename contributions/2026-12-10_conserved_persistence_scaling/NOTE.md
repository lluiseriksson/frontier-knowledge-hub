# Dynamical scaling for the spacial distribution of persistent sites for conserved dynamics in one dimension (`arXiv:2612.09380`)

- **Cycle:** `#2975` | **Contrib:** `#24120` | **Sweep:** `#26766`
- **Opportunity ID:** `OPP-2026-12-10-26671`
- **Domain:** `Statistical Mechanics & Persistence Scaling (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_conserved_persistence.py`](./verify_conserved_persistence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=404851ca315ffb354c90a35668be5622327a88e917266a09174abd2c6e37f5e5`
- **Lean 4.36.0 Module:** [`ConservedPersistenceScaling.lean`](./ConservedPersistenceScaling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cyclic spatial persistence correlator C(r,t) = <rho_i rho_{i+r}>/<rho_i> in [0, 1] and cyclic symmetry eq:cr, scaling relation alpha = z * theta eq:azt, and Kawasaki conserved-swap magnetization invariance.

- Verified 3 exact-Q suites covering cyclic binary persistence correlators C(r) == C(N-r), alpha = z*theta scaling ratios, and Kawasaki swap conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including persistent_indicator_sq, kawasaki_swap_conserves_sum, and scaling_exponent_azt (ALL_ZERO_BAD)
