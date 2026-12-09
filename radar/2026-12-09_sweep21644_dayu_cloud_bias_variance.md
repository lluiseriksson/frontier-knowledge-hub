# Sweep #21644 — DaYu-3DCloudRet: Retrieval of 3D Cloud Properties From Dual-Geostationary Satellite Observations Using a Conditional Diffusion Model (`arXiv:2612.11057`, Cycle #2302)

- **Date:** 2026-12-09
- **Paper:** *DaYu-3DCloudRet: Retrieval of 3D Cloud Properties From Dual-Geostationary Satellite Observations Using a Conditional Diffusion Model*, `arXiv:2612.11057` (`3D Cloud Retrieval & Diffusion Bias-Variance Theory (physics.ao-ph)`)
- **Contribution:** [#19648 — `contributions/2026-12-09_dayu_cloud_bias_variance/NOTE.md`](../contributions/2026-12-09_dayu_cloud_bias_variance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21674` | **Verifier SHA-256:** `2b9686d38e020647921d605a4d6e8a73e54d1eab2327538284a2e537754e9d0f`
- **Verification:** **CLEAN PASS** — `python -W error verify_dayu_cloud_bias_variance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DayuCloudBiasVariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cloud retrieval MBE/MAE/RMSE ensembles confirming MBE^2 <= MSE exact pairwise variance split
- Formalized 20 Init-only Lean 4.36.0 theorems including mbe_mse_split3, mbe_sq_le_mse3, and pairVar3_shift (ALL_ZERO_BAD)
