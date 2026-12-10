# Social Harness: Continual Self-Improvement for Robot Social Intelligence (`arXiv:2612.08766`)

- **Cycle:** `#3210` | **Contrib:** `#25465` | **Sweep:** `#28336`
- **Opportunity ID:** `OPP-2026-12-10-28241`
- **Domain:** `Robotics / Artificial Intelligence (cs.RO; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_social_harness_self_improv.py`](./verify_social_harness_self_improv.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d2448e0c5eba0e611c3a1cdcaa4ae6602897b660533c3a227e4e223c5f09a7ef`
- **Lean 4.36.0 Module:** [`SocialHarnessSelfImprov.lean`](./SocialHarnessSelfImprov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies counterfactual policy reward gap telescoping hat_Delta_{CF} = 1/40 eq:avg, exact win/regression/tie rate simplex WR + RR + TR = 1 eq:rates, and Monte Carlo rollout empirical expectation linearity eq:actions.

- Verified 3 exact-Q counterfactual evaluation suites confirming telescoping reward gains, simplex rate conservation (1/2, 1/4, 1/4), and rollout mean linearity
- Formalized 20 Init-only Lean 4.36.0 theorems including counterfactual_gain_telescoping, win_regression_tie_partition, and non_regression_gate (ALL_ZERO_BAD)
