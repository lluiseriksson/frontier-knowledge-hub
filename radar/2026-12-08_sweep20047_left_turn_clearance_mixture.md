# Sweep #20047 — Interpretable Prediction of Human Drivers' Crossing Order and Pre-Entry Speed Reduction in Unprotected Left-Turn Interactions (`arXiv:2612.11530`, Cycle #2040)

- **Date:** 2026-12-08
- **Paper:** *Interpretable Prediction of Human Drivers' Crossing Order and Pre-Entry Speed Reduction in Unprotected Left-Turn Interactions*, `arXiv:2612.11530` (`Autonomous Driving & Mixture Prediction (cs.RO)`)
- **Contribution:** [#18551 — `contributions/2026-12-08_left_turn_clearance_mixture/NOTE.md`](../contributions/2026-12-08_left_turn_clearance_mixture/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20077` | **Verifier SHA-256:** `180efd6b3bbd0c023389c132c1138184dd42a0a81692abc57de55e6b01905d14`
- **Verification:** **CLEAN PASS** — `python -W error verify_left_turn_clearance_mixture.py` -> `CHECKS=26`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LeftTurnClearanceMixture.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 26 exact-Q convex crossing mixtures, pre-entry slowing ratios, and clearance time intervals
- Formalized 20 Init-only Lean 4.36.0 theorems including mixVal_upper_bound, mixVal_lower_bound, and clearance_ego_first_pos (ALL_ZERO_BAD)
