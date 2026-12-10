# A Sufficient Condition For Singular Extremal Solutions on a Prescribed Domain (`arXiv:2612.08423`)

- **Cycle:** `#3320` | **Contrib:** `#25905` | **Sweep:** `#28891`
- **Opportunity ID:** `OPP-2026-12-10-28796`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_singular_extremal_domain_pde.py`](./verify_singular_extremal_domain_pde.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=90ec21e945ef8e716f25e5a65c2b7b9e7429255d45f9cecb9d9cfc3450707654`
- **Lean 4.36.0 Module:** [`SingularExtremalDomainPde.lean`](./SingularExtremalDomainPde.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies critical Hardy-Brezis constants m = 8, c_n = 16, H_dy = 16, and exact root relation beta^2 + m*beta = 4 (eq:beta), ellipsoidal containment 11/18 < 1 < 49/36 (eq:ellip), and discrete Dirichlet quadratic stability Q = 3 >= 0 (eq:form-intro).

- Verified 3 exact-Q nonlinear-PDE suites confirming Hardy constants for n>=10, ellipsoidal membership boundaries, and positive stability quadratic forms
- Formalized 20 Init-only Lean 4.36.0 theorems including hardy_dimension_shift, singular_blowup_coeff, and quadratic_stability_nonneg (ALL_ZERO_BAD)
