# Sweep #25753 — The Reach of a Runner with a Speed Limit: Optimal Turning, Minimum Time, and Who Reaches the Ball First (`arXiv:2612.09696`, Cycle #2852)

- **Date:** 2026-12-10
- **Paper:** *The Reach of a Runner with a Speed Limit: Optimal Turning, Minimum Time, and Who Reaches the Ball First*, `arXiv:2612.09696` (`Optimal Control & Sweeping Processes, Speed-Limited Runner Reachability (math.OC)`)
- **Contribution:** [#23242 — `contributions/2026-12-10_speed_limited_runner_reach/NOTE.md`](../contributions/2026-12-10_speed_limited_runner_reach/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25658` | **Verifier SHA-256:** `ccb59a9d1c0146e5fd2b1bb73628ec23e4b3161dada346dd78bf7edfabf29f24`
- **Verification:** **CLEAN PASS** — `python -W error verify_runner_reach.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpeedLimitedRunnerReach.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering zero-drag reach radius (1/2)*alpha*tau^2, Hausdorff state sensitivity, and rational Taylor turning lag > 0
- Formalized 20 Init-only Lean 4.36.0 theorems including two_disc_inner_le_outer, reach_zero_drag_monotone_tau, and speed_limit_admissible_abs (ALL_ZERO_BAD)
