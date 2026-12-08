# Callboard: Agent-Assisted Venue Recommendation, Publication Planning and Deadline Tracking (`arXiv:2612.11364`)

- **Cycle:** `#2209` | **Contrib:** `#18875` | **Sweep:** `#20661`
- **Opportunity ID:** `OPP-2026-12-08-20691`
- **Domain:** `Scholarly Venue Scoring & Bayesian Log-Odds Calibration (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_callboard_venue_decay_weights.py`](./verify_callboard_venue_decay_weights.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e6696c40b02d1567395b58c69b75c936e2ef561cb921628aa75526d6ff04dac5`
- **Lean 4.36.0 Module:** [`lean/CallboardVenueDecayWeights.lean`](./lean/CallboardVenueDecayWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Callboard venue decay denominator bounds (15 + r)(20 + 3a) >= 300 and bilinear Bayesian log-odds predictor monotonicity.

- Verified 3 exact-Q rank/age schedules confirming bounded rational decay weights and exact log-odds ablation identities
- Formalized 20 Init-only Lean 4.36.0 theorems including decayDen_ge_base, decayDen_mono, and logitLin_no_stage (ALL_ZERO_BAD)
