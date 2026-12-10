# When Does Task Alignment Survive Distribution Shift? A Controlled Low-Rank Feature Synthesis Benchmark (`arXiv:2612.09556`)

- **Cycle:** `#2909` | **Contrib:** `#23674` | **Sweep:** `#26255`
- **Opportunity ID:** `OPP-2026-12-10-26160`
- **Domain:** `Machine Learning & Distribution Shift (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_task_alignment_shift.py`](./verify_task_alignment_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=35df338260d5c5ab65881c8d26eb7dec89c18f2efc8c902d4e3fe8f2c3821aa2`
- **Lean 4.36.0 Module:** [`TaskAlignmentShift.lean`](./TaskAlignmentShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quadratic transfer risk R_rho(B, b) via block covariance S_rho, exact two-regime linear shift law R_rho - R_{rho_0} = ((rho - rho_0)/2)*(tr(B_c^T B_n) - tr(B_n^T D)), closed-form optimum, and ridge normal equations.

- Verified 3 exact-Q matrix suites covering the exact R_rho - R_{rho_0} shift identity, Schur-complement global optimum, and 1e-3 ridge normal equation solve
- Formalized 20 Init-only Lean 4.36.0 theorems including risk_shift_linear_in_rho, ridge_det_pos_margin, and schur_cov_pos_def (ALL_ZERO_BAD)
