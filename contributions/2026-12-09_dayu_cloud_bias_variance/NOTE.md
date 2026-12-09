# DaYu-3DCloudRet: Retrieval of 3D Cloud Properties From Dual-Geostationary Satellite Observations Using a Conditional Diffusion Model (`arXiv:2612.11057`)

- **Cycle:** `#2302` | **Contrib:** `#19648` | **Sweep:** `#21644`
- **Opportunity ID:** `OPP-2026-12-09-21674`
- **Domain:** `3D Cloud Retrieval & Diffusion Bias-Variance Theory (physics.ao-ph)`
- **Python Verifier (`-W error`):** [`verify_dayu_cloud_bias_variance.py`](./verify_dayu_cloud_bias_variance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2b9686d38e020647921d605a4d6e8a73e54d1eab2327538284a2e537754e9d0f`
- **Lean 4.36.0 Module:** [`lean/DayuCloudBiasVariance.lean`](./lean/DayuCloudBiasVariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 3-sample MBE^2 vs RMSE^2 bias-variance identity (sum e_i)^2 + sum_{i<j}(e_i - e_j)^2 = 3*sum e_i^2 and shift invariance.

- Verified 3 exact-Q cloud retrieval MBE/MAE/RMSE ensembles confirming MBE^2 <= MSE exact pairwise variance split
- Formalized 20 Init-only Lean 4.36.0 theorems including mbe_mse_split3, mbe_sq_le_mse3, and pairVar3_shift (ALL_ZERO_BAD)
