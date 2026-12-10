# Sweep #26271 — Reducing the Sample Complexity of Sampling-based Control via Horizon Splitting (`arXiv:2612.09522`, Cycle #2925)

- **Date:** 2026-12-10
- **Paper:** *Reducing the Sample Complexity of Sampling-based Control via Horizon Splitting*, `arXiv:2612.09522` (`Robotics & Control Theory (cs.RO; eess.SY)`)
- **Contribution:** [#23690 — `contributions/2026-12-10_horizon_splitting_control/NOTE.md`](../contributions/2026-12-10_horizon_splitting_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26176` | **Verifier SHA-256:** `cf6ea1ec1c85dd89afc8031cf8d3b40bb37e0ffbfff2c2a63a11af61fdb46a6f`
- **Verification:** **CLEAN PASS** — `python -W error verify_horizon_splitting.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HorizonSplittingControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering box product decomposition for T in {2,3,4}, Bellman cost telescoping across split segments, and complement measure decay (4/5)^t
- Formalized 20 Init-only Lean 4.36.0 theorems including product_box_le_stage, complement_measure_cap, and bellman_horizon_split_exact (ALL_ZERO_BAD)
