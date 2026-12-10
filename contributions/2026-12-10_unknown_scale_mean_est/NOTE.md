# Unknown-Scale Sharp Mean Estimation under Finite Covariance (`arXiv:2612.09049`)

- **Cycle:** `#3097` | **Contrib:** `#24987` | **Sweep:** `#27778`
- **Opportunity ID:** `OPP-2026-12-10-27683`
- **Domain:** `Statistics Theory / Algorithms / ML (math.ST; cs.DS; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_unknown_scale_mean_est.py`](./verify_unknown_scale_mean_est.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=af9a9816ebd0665b5328cc5542db9c651c234e27a81cdd1083a75adaccc5164e`
- **Lean 4.36.0 Module:** [`UnknownScaleMeanEst.lean`](./UnknownScaleMeanEst.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quadratic completion defect lower envelope eq:comp-defect, scalar parameter balance eq:scalaridentity, and Gaussian leading-constant window scaling thm:gaussian-window.

- Verified 3 exact-Q high-dimensional mean-estimation suites confirming exact square-completion lower bound A0 - C0^2/(2E), rational scalar identity, and d/L, L/N product bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including comp_defect_square_identity, comp_defect_lower_bound, and scalar_balance_cleared (ALL_ZERO_BAD)
