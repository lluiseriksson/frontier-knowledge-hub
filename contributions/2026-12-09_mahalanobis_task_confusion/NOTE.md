# A Mahalanobis Margin Bound on Task Confusion in Pretrained Class-Incremental Learning: From Infeasibility to Exponential Attenuation (`arXiv:2612.10430`)

- **Cycle:** `#2577` | **Contrib:** `#21467` | **Sweep:** `#23698`
- **Opportunity ID:** `OPP-2026-12-09-23603`
- **Domain:** `Continual Representation Learning & Mahalanobis Task-Confusion Bounds (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_mahalanobis_task_confusion.py`](./verify_mahalanobis_task_confusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a5b6d32643523eb5914296d5e2726534e33d6a46e5e6de2a808a4e09854d6638`
- **Lean 4.36.0 Module:** [`lean/MahalanobisTaskConfusion.lean`](./lean/MahalanobisTaskConfusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies pooled-covariance Mahalanobis distance symmetry gamma_ij = gamma_ji >= 0, task prefactor M*C^2*T*(T-1)/(N-1), and kappa relaxation.

- Verified 3 exact-Q pooled covariance Mahalanobis symmetry, T(T-1) task confusion prefactor, and condition number bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pooled_mahalanobis_symm, tc_prefactor_nonneg, and single_task_zero_confusion (ALL_ZERO_BAD)
