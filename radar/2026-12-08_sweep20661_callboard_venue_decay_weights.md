# Sweep #20661 — Callboard: Agent-Assisted Venue Recommendation, Publication Planning and Deadline Tracking (`arXiv:2612.11364`, Cycle #2209)

- **Date:** 2026-12-08
- **Paper:** *Callboard: Agent-Assisted Venue Recommendation, Publication Planning and Deadline Tracking*, `arXiv:2612.11364` (`Scholarly Venue Scoring & Bayesian Log-Odds Calibration (cs.CL)`)
- **Contribution:** [#18875 — `contributions/2026-12-08_callboard_venue_decay_weights/NOTE.md`](../contributions/2026-12-08_callboard_venue_decay_weights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20691` | **Verifier SHA-256:** `e6696c40b02d1567395b58c69b75c936e2ef561cb921628aa75526d6ff04dac5`
- **Verification:** **CLEAN PASS** — `python -W error verify_callboard_venue_decay_weights.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CallboardVenueDecayWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rank/age schedules confirming bounded rational decay weights and exact log-odds ablation identities
- Formalized 20 Init-only Lean 4.36.0 theorems including decayDen_ge_base, decayDen_mono, and logitLin_no_stage (ALL_ZERO_BAD)
