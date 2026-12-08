# Interpretable Prediction of Human Drivers' Crossing Order and Pre-Entry Speed Reduction in Unprotected Left-Turn Interactions (`arXiv:2612.11530`)

- **Cycle:** `#2040` | **Contrib:** `#18551` | **Sweep:** `#20047`
- **Opportunity ID:** `OPP-2026-12-08-20077`
- **Domain:** `Autonomous Driving & Mixture Prediction (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_left_turn_clearance_mixture.py`](./verify_left_turn_clearance_mixture.py) — `CHECKS=26`, `OVERALL: ALL PASS`, `CERT_SHA256=180efd6b3bbd0c023389c132c1138184dd42a0a81692abc57de55e6b01905d14`
- **Lean 4.36.0 Module:** [`lean/LeftTurnClearanceMixture.lean`](./lean/LeftTurnClearanceMixture.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-mode convex mixture speed-reduction enclosure D_hat in [min, max], normalized deceleration ratio in [0, 1], and clearance sign partitioning.

- Verified 26 exact-Q convex crossing mixtures, pre-entry slowing ratios, and clearance time intervals
- Formalized 20 Init-only Lean 4.36.0 theorems including mixVal_upper_bound, mixVal_lower_bound, and clearance_ego_first_pos (ALL_ZERO_BAD)
