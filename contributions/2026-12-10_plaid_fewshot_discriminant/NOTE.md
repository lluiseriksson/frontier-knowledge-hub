# PLAID: Patch Gaussian Latent Discriminant Modeling for Few-Shot Biometric Image Verification (`arXiv:2612.08487`)

- **Cycle:** `#3293` | **Contrib:** `#25878` | **Sweep:** `#28864`
- **Opportunity ID:** `OPP-2026-12-10-28769`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_plaid_fewshot_discriminant.py`](./verify_plaid_fewshot_discriminant.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=73c193d3a14b2e6cf15be97239be25302eb77f605691131ce742b760e8b8d1be`
- **Lean 4.36.0 Module:** [`PlaidFewshotDiscriminant.lean`](./PlaidFewshotDiscriminant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bessel-corrected sample covariance positive-definiteness det = 23/4 > 0 (equ:feature_modling), pooled shrinkage within-class covariance Sigma_hat = diag(17/5, 61/25) >= lam*I (equ:winthin_class_variance), and exact shrinkage trace 146/25.

- Verified 3 exact-Q few-shot biometric discriminant suites confirming Bessel sample SPD covariance det=23/4, pooled shrinkage eigenvalue floor, and trace linearity
- Formalized 20 Init-only Lean 4.36.0 theorems including centered_mean_zero_two, pooled_shrinkage_floor, and sample_cov_reg_strict_pos (ALL_ZERO_BAD)
