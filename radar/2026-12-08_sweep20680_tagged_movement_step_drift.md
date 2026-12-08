# Sweep #20680 — Bayesian Inference for Animal Movement Model with Application to Acoustically Tagged Fish Data (`arXiv:2612.11227`, Cycle #2228)

- **Date:** 2026-12-08
- **Paper:** *Bayesian Inference for Animal Movement Model with Application to Acoustically Tagged Fish Data*, `arXiv:2612.11227` (`Bayesian Animal Movement Telemetry Models (stat.ME, stat.AP, stat.CO)`)
- **Contribution:** [#18894 — `contributions/2026-12-08_tagged_movement_step_drift/NOTE.md`](../contributions/2026-12-08_tagged_movement_step_drift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20710` | **Verifier SHA-256:** `dc1df1aecf61d6f3c91b345479bbd05431fb65cf954542c01c89fb90a195f982`
- **Verification:** **CLEAN PASS** — `python -W error verify_tagged_movement_step_drift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TaggedMovementStepDrift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q acoustic-tag trajectories confirming finite-horizon step scaling and Euclidean step norm conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including remHorizon_step_decay, dispSq_unit, and remHorizon_pos (ALL_ZERO_BAD)
