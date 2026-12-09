# Sweep #22166 — Ground state solutions of nonlinear Schrodinger equations with point interaction under the effect of general nonlinearities (`arXiv:2612.10876`, Cycle #2379)

- **Date:** 2026-12-09
- **Paper:** *Ground state solutions of nonlinear Schrodinger equations with point interaction under the effect of general nonlinearities*, `arXiv:2612.10876` (`Point-Interaction Nonlinear Schrodinger Equations & Krein Resolvents (math.AP)`)
- **Contribution:** [#20115 — `contributions/2026-12-09_nls_point_defect_boundary/NOTE.md`](../contributions/2026-12-09_nls_point_defect_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22196` | **Verifier SHA-256:** `86c17c2e1458d58726bf25dd29b91c3a5edd966579941623cdc785665ea780af`
- **Verification:** **CLEAN PASS** — `python -W error verify_nls_point_defect_boundary.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NlsPointDefectBoundary.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q point-interaction boundary trace, 3D Krein shift monotonicity, and resonance threshold omega_alpha checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kreinCoeff_pos, traceVal_ge_free, and actionGap_nonneg (ALL_ZERO_BAD)
