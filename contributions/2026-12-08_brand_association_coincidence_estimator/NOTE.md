# Is There a "17" for Brands? Category-Specific Brand Associations in Real Consumer AI Prompts (`arXiv:2612.11509`)

- **Cycle:** `#2113` | **Contrib:** `#18779` | **Sweep:** `#20565`
- **Opportunity ID:** `OPP-2026-12-08-20595`
- **Domain:** `Consumer Retrieval Coincidence & Empirical Estimation (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_brand_association_coincidence_estimator.py`](./verify_brand_association_coincidence_estimator.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=850105f51c93898e6fd89794d1b31075f1f24bdbb834f7f78d8c821d6dfd967d`
- **Lean 4.36.0 Module:** [`lean/BrandAssociationCoincidenceEstimator.lean`](./lean/BrandAssociationCoincidenceEstimator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unbiased coincidence estimator A(c, c) in [0, 1] via superadditive pair counts and simplex inner-product bounds A(c, d) in [0, 1].

- Verified 6 exact-Q category brand frequency coincidence estimators and probability simplex dot associations
- Formalized 20 Init-only Lean 4.36.0 theorems including pairCnt_superadd, pairDen_anti_uc, and dotAssoc2_le_one (ALL_ZERO_BAD)
