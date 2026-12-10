# Out-of-Cluster Interference Mitigation for Clustered Rate-Splitting-Based Cell-Free Multiple-Antenna Networks (`arXiv:2612.09136`)

- **Cycle:** `#3062` | **Contrib:** `#24577` | **Sweep:** `#27298`
- **Opportunity ID:** `OPP-2026-12-10-27203`
- **Domain:** `Information Theory & Wireless Communications (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_clustered_rate_splitting.py`](./verify_clustered_rate_splitting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=325a8292f329b88866bc0306af9ad09e40dee49059412dc245f8225e8af5d05b`
- **Lean 4.36.0 Module:** [`ClusteredRateSplitting.lean`](./ClusteredRateSplitting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies common+private transmit power conservation, zero-diagonal OOC matrix structure, imperfect CSI variance splitting Var(tau*g) = Var(ghat)+Var(gtilde), and OOC-mitigated SINR gain.

- Verified 3 exact-Q precoding and SINR suites confirming power feasibility <= P_max, MMSE variance decomposition, and SINR improvement from 3/2 to 18/7
- Formalized 20 Init-only Lean 4.36.0 theorems including csi_variance_decomposition, ooc_mitigation_denom_drop, and mmse_estimation_error_bound (ALL_ZERO_BAD)
