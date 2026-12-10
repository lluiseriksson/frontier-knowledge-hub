# Effective Participation under Local Privacy in Federated Offline Reinforcement Learning (`arXiv:2612.08804`)

- **Cycle:** `#3196` | **Contrib:** `#25451` | **Sweep:** `#28322`
- **Opportunity ID:** `OPP-2026-12-10-28227`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_federated_offline_rl_privacy.py`](./verify_federated_offline_rl_privacy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ca59fcf5adbcc2590836cd2973402c33493d6a506ef07765d5dccbcf0dab2fea`
- **Lean 4.36.0 Module:** [`FederatedOfflineRlPrivacy.lean`](./FederatedOfflineRlPrivacy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2H adaptive zCDP composition thm:privacy, Frobenius clipping budget ratio eq:Ub, effective participation M_eff and M_* eq:Meff/eq:Mstar, and matrix concentrability ordering eq:matrix-concentrability.

- Verified 3 exact-Q federated offline RL privacy suites confirming horizon zCDP balance, exact U_b^2 = 4*H^2*N_m*U_Lambda scaling, and spectral concentrability C^* = 3
- Formalized 20 Init-only Lean 4.36.0 theorems including zcdp_horizon_composition, clipping_budget_sq_identity, and concentrability_lower_one (ALL_ZERO_BAD)
