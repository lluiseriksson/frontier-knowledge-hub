# HRFlowNet: Hierarchical Reaction-Driven GFlowNet for Million-Scale Building-Block Libraries (`arXiv:2612.10833`)

- **Cycle:** `#2399` | **Contrib:** `#20525` | **Sweep:** `#22631`
- **Opportunity ID:** `OPP-2026-12-09-22221`
- **Domain:** `Hierarchical Reaction-Driven GFlowNet Trajectory Balance (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_hrflownet_trajectory_balance.py`](./verify_hrflownet_trajectory_balance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=751d1769e4b85f13e20faee1952973934232938a9edf301cabd37cfd398c8219`
- **Lean 4.36.0 Module:** [`lean/HrFlowNetTrajectoryBalance.lean`](./lean/HrFlowNetTrajectoryBalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GFlowNet trajectory balance Z*P_F = R*P_B, multi-route molecular aggregation, and hierarchical branching partitions.

- Verified 3 exact-Q trajectory-balance conservation, Gibbs partition normalization, and local branching sum-to-one checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hierStepProb_nonneg, trajBalDiff_zero_iff_eq, and aggFlow_add_routes (ALL_ZERO_BAD)
