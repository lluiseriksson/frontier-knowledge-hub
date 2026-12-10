# Sweep #26746 — TRACE-FRL: Utility-Guided and Privacy-Aware Coordinated Exploration in Heterogeneous Personalised Federated Reinforcement Learning (`arXiv:2612.09439`, Cycle #2955)

- **Date:** 2026-12-10
- **Paper:** *TRACE-FRL: Utility-Guided and Privacy-Aware Coordinated Exploration in Heterogeneous Personalised Federated Reinforcement Learning*, `arXiv:2612.09439` (`Reinforcement Learning & Federated Learning (cs.LG)`)
- **Contribution:** [#24100 — `contributions/2026-12-10_trace_frl_safe_exploration/NOTE.md`](../contributions/2026-12-10_trace_frl_safe_exploration/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26651` | **Verifier SHA-256:** `d51381669e52ae98ec79cf90768a04118bf5baa03b742c03a2ebf5ea4aeb74c5`
- **Verification:** **CLEAN PASS** — `python -W error verify_trace_frl.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TraceFRLSafeExploration.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering importance weight bounds, safe action set intersection, and capped utility penalty envelopes
- Formalized 20 Init-only Lean 4.36.0 theorems including weight_lower_bound, weight_monotone_antitone, and ref_action_in_safe (ALL_ZERO_BAD)
