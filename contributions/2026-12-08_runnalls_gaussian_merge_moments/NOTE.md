# Nearest-Neighbor Acceleration of Kullback-Leibler Gaussian Mixture Reduction (`arXiv:2612.11279`)

- **Cycle:** `#2200` | **Contrib:** `#18866` | **Sweep:** `#20652`
- **Opportunity ID:** `OPP-2026-12-08-20682`
- **Domain:** `Kullback-Leibler Gaussian Mixture Reduction (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_runnalls_gaussian_merge_moments.py`](./verify_runnalls_gaussian_merge_moments.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=99d42049752cf445181bb1af6b2e0d09c061489baf82020caca0657beb5d1008`
- **Lean 4.36.0 Module:** [`lean/RunnallsGaussianMergeMoments.lean`](./lean/RunnallsGaussianMergeMoments.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Runnalls moment-matching merge variance excess w_i w_j (m_i - m_j)^2 >= 0, translation invariance, and second-moment conservation.

- Verified 3 exact-Q Gaussian component pairs confirming second-moment preservation under Runnalls KL covariance merging
- Formalized 20 Init-only Lean 4.36.0 theorems including excessVarScaled_nonneg, mergedVarScaled_shift, and mergedVarScaled_ge_mix (ALL_ZERO_BAD)
