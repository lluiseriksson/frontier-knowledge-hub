# Bootstrapped Bayesian Method for the Pearson Correlation Test: B-FBST Approach (`arXiv:2612.09070`)

- **Cycle:** `#3087` | **Contrib:** `#24977` | **Sweep:** `#27768`
- **Opportunity ID:** `OPP-2026-12-10-27673`
- **Domain:** `Statistics Methodology (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_pearson_fbst.py`](./verify_pearson_fbst.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=005424e486f700d10c7bc88f78e33efef60886f1a822e8b13f77f792d9b2817d`
- **Lean 4.36.0 Module:** [`BootstrappedPearsonFBST.lean`](./BootstrappedPearsonFBST.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sample Pearson r^2 <= 1 via exact Lagrange Cauchy-Schwarz defect identity eq:auto002, t_obs^2 = (n-2)*r^2/(1-r^2) eq:auto005, and full affine scale-shift invariance.

- Verified 3 exact-Q statistical correlation suites confirming exact Lagrange defect equality, affine transformation invariance, and collinear r^2=1 / orthogonal r^2=0 limits
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_two_point_identity, pearson_cauchy_schwarz_two, and t_stat_cleared_identity (ALL_ZERO_BAD)
