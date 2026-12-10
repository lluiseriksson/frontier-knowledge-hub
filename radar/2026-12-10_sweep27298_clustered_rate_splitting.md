# Sweep #27298 — Out-of-Cluster Interference Mitigation for Clustered Rate-Splitting-Based Cell-Free Multiple-Antenna Networks (`arXiv:2612.09136`, Cycle #3062)

- **Date:** 2026-12-10
- **Paper:** *Out-of-Cluster Interference Mitigation for Clustered Rate-Splitting-Based Cell-Free Multiple-Antenna Networks*, `arXiv:2612.09136` (`Information Theory & Wireless Communications (cs.IT)`)
- **Contribution:** [#24577 — `contributions/2026-12-10_clustered_rate_splitting/NOTE.md`](../contributions/2026-12-10_clustered_rate_splitting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27203` | **Verifier SHA-256:** `325a8292f329b88866bc0306af9ad09e40dee49059412dc245f8225e8af5d05b`
- **Verification:** **CLEAN PASS** — `python -W error verify_clustered_rate_splitting.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ClusteredRateSplitting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q precoding and SINR suites confirming power feasibility <= P_max, MMSE variance decomposition, and SINR improvement from 3/2 to 18/7
- Formalized 20 Init-only Lean 4.36.0 theorems including csi_variance_decomposition, ooc_mitigation_denom_drop, and mmse_estimation_error_bound (ALL_ZERO_BAD)
