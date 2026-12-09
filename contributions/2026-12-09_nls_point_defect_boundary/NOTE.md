# Ground state solutions of nonlinear Schrodinger equations with point interaction under the effect of general nonlinearities (`arXiv:2612.10876`)

- **Cycle:** `#2379` | **Contrib:** `#20115` | **Sweep:** `#22166`
- **Opportunity ID:** `OPP-2026-12-09-22196`
- **Domain:** `Point-Interaction Nonlinear Schrodinger Equations & Krein Resolvents (math.AP)`
- **Python Verifier (`-W error`):** [`verify_nls_point_defect_boundary.py`](./verify_nls_point_defect_boundary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=86c17c2e1458d58726bf25dd29b91c3a5edd966579941623cdc785665ea780af`
- **Lean 4.36.0 Module:** [`lean/NlsPointDefectBoundary.lean`](./lean/NlsPointDefectBoundary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies point-defect Krein boundary charge positivity phi_lam(0) = (alpha + xi_lam)*q(u) > 0 and ground-state threshold monotonicity.

- Verified 3 exact-Q point-interaction boundary trace, 3D Krein shift monotonicity, and resonance threshold omega_alpha checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kreinCoeff_pos, traceVal_ge_free, and actionGap_nonneg (ALL_ZERO_BAD)
