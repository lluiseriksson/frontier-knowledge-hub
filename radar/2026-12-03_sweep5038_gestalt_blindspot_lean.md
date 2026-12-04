# Sweep #5038 — Disentangling 3D Gestalt Completion and Dual-Uncertainty Blind-Spot Reasoning in Autonomous Driving: Constructive Lean 4 Universal Blind-Spot Voxel Conservation proving directly observed scene voxels `vObs` plus occluded blind-spot voxels `vBlind` (`vObs + vBlind = vTot`) satisfy `vObs <= vTot ∧ vTot - vObs = vBlind` (`arXiv:2612.05038`)

- **Date (UTC):** 2026-12-04T19:00:02Z
- **Original author(s):** Zhenyu Li ([arXiv:2612.05038](https://arxiv.org/abs/2612.05038))
- **Contribution:** `contributions/2026-12-04_gestalt-blindspot-lean` (#4892)
- **Verification:** Python `0/0/0` (`136a584dd2e5b177`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Blind-Spot Voxel Conservation proving directly observed scene voxels `vObs` plus occluded blind-spot voxels `vBlind` (`vObs + vBlind = vTot`) satisfy `vObs <= vTot ∧ vTot - vObs = vBlind` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Autonomous Driving 3D Gestalt Completion Observed-vs-Blind-Spot Conservation) (`0/0/0`):** exact arithmetic audit (`136a584dd2e5b177`).
