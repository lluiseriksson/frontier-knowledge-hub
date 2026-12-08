# Bayesian Inference for Animal Movement Model with Application to Acoustically Tagged Fish Data (`arXiv:2612.11227`)

- **Cycle:** `#2228` | **Contrib:** `#18894` | **Sweep:** `#20680`
- **Opportunity ID:** `OPP-2026-12-08-20710`
- **Domain:** `Bayesian Animal Movement Telemetry Models (stat.ME, stat.AP, stat.CO)`
- **Python Verifier (`-W error`):** [`verify_tagged_movement_step_drift.py`](./verify_tagged_movement_step_drift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=dc1df1aecf61d6f3c91b345479bbd05431fb65cf954542c01c89fb90a195f982`
- **Lean 4.36.0 Module:** [`lean/TaggedMovementStepDrift.lean`](./lean/TaggedMovementStepDrift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies remaining movement horizon T - (t - 1) >= 1 monotonicity and unit-circle polar displacement norm invariance (D cos)^2 + (D sin)^2 = D^2.

- Verified 3 exact-Q acoustic-tag trajectories confirming finite-horizon step scaling and Euclidean step norm conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including remHorizon_step_decay, dispSq_unit, and remHorizon_pos (ALL_ZERO_BAD)
