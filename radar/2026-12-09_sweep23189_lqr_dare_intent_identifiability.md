# Sweep #23189 — Secure Cyber-Physical Systems against Intent-Inference Attacks (`arXiv:2612.10617`, Cycle #2513)

- **Date:** 2026-12-09
- **Paper:** *Secure Cyber-Physical Systems against Intent-Inference Attacks*, `arXiv:2612.10617` (`Cyber-Physical Systems, DARE Fixed Points & Gain Mixture Identifiability (eess.SY)`)
- **Contribution:** [#21018 — `contributions/2026-12-09_lqr_dare_intent_identifiability/NOTE.md`](../contributions/2026-12-09_lqr_dare_intent_identifiability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22715` | **Verifier SHA-256:** `244db165928396440459612052e7d8bdcd1d3487fa3d602187004b0ca5d34fa3`
- **Verification:** **CLEAN PASS** — `python -W error verify_lqr_dare_intent_identifiability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LqrDareIntentIdentifiability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q DARE Riccati fixed-point, cost-matrix trace simplex, and gain-mixture separation margin checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dare_schur_identity, closed_loop_deadbeat, and stage_cost_nonneg (ALL_ZERO_BAD)
