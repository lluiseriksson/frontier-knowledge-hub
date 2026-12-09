# Sweep #22631 — HRFlowNet: Hierarchical Reaction-Driven GFlowNet for Million-Scale Building-Block Libraries (`arXiv:2612.10833`, Cycle #2399)

- **Date:** 2026-12-09
- **Paper:** *HRFlowNet: Hierarchical Reaction-Driven GFlowNet for Million-Scale Building-Block Libraries*, `arXiv:2612.10833` (`Hierarchical Reaction-Driven GFlowNet Trajectory Balance (cs.LG)`)
- **Contribution:** [#20525 — `contributions/2026-12-09_hrflownet_trajectory_balance/NOTE.md`](../contributions/2026-12-09_hrflownet_trajectory_balance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22221` | **Verifier SHA-256:** `751d1769e4b85f13e20faee1952973934232938a9edf301cabd37cfd398c8219`
- **Verification:** **CLEAN PASS** — `python -W error verify_hrflownet_trajectory_balance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HrFlowNetTrajectoryBalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q trajectory-balance conservation, Gibbs partition normalization, and local branching sum-to-one checks
- Formalized 20 Init-only Lean 4.36.0 theorems including hierStepProb_nonneg, trajBalDiff_zero_iff_eq, and aggFlow_add_routes (ALL_ZERO_BAD)
