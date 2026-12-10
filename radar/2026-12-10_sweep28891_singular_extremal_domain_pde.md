# Sweep #28891 — A Sufficient Condition For Singular Extremal Solutions on a Prescribed Domain (`arXiv:2612.08423`, Cycle #3320)

- **Date:** 2026-12-10
- **Paper:** *A Sufficient Condition For Singular Extremal Solutions on a Prescribed Domain*, `arXiv:2612.08423` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25905 — `contributions/2026-12-10_singular_extremal_domain_pde/NOTE.md`](../contributions/2026-12-10_singular_extremal_domain_pde/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28796` | **Verifier SHA-256:** `90ec21e945ef8e716f25e5a65c2b7b9e7429255d45f9cecb9d9cfc3450707654`
- **Verification:** **CLEAN PASS** — `python -W error verify_singular_extremal_domain_pde.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SingularExtremalDomainPde.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q nonlinear-PDE suites confirming Hardy constants for n>=10, ellipsoidal membership boundaries, and positive stability quadratic forms
- Formalized 20 Init-only Lean 4.36.0 theorems including hardy_dimension_shift, singular_blowup_coeff, and quadratic_stability_nonneg (ALL_ZERO_BAD)
