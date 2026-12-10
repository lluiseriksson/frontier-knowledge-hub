# TRACE-FRL: Utility-Guided and Privacy-Aware Coordinated Exploration in Heterogeneous Personalised Federated Reinforcement Learning (`arXiv:2612.09439`)

- **Cycle:** `#2955` | **Contrib:** `#24100` | **Sweep:** `#26746`
- **Opportunity ID:** `OPP-2026-12-10-26651`
- **Domain:** `Reinforcement Learning & Federated Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_trace_frl.py`](./verify_trace_frl.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d51381669e52ae98ec79cf90768a04118bf5baa03b742c03a2ebf5ea4aeb74c5`
- **Lean 4.36.0 Module:** [`TraceFRLSafeExploration.lean`](./TraceFRLSafeExploration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies behavior-policy importance weights w(s,a) = 2 - b(a|s) in [1, 2], support policy filter A_sup and safety envelope containment A_safe subset A_sup intersect A_rho, and capped utility reward bounds min(10 f(g)^2, 100).

- Verified 3 exact-Q suites covering importance weight bounds, safe action set intersection, and capped utility penalty envelopes
- Formalized 20 Init-only Lean 4.36.0 theorems including weight_lower_bound, weight_monotone_antitone, and ref_action_in_safe (ALL_ZERO_BAD)
