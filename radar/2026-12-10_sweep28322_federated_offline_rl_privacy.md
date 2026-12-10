# Sweep #28322 — Effective Participation under Local Privacy in Federated Offline Reinforcement Learning (`arXiv:2612.08804`, Cycle #3196)

- **Date:** 2026-12-10
- **Paper:** *Effective Participation under Local Privacy in Federated Offline Reinforcement Learning*, `arXiv:2612.08804` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25451 — `contributions/2026-12-10_federated_offline_rl_privacy/NOTE.md`](../contributions/2026-12-10_federated_offline_rl_privacy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28227` | **Verifier SHA-256:** `ca59fcf5adbcc2590836cd2973402c33493d6a506ef07765d5dccbcf0dab2fea`
- **Verification:** **CLEAN PASS** — `python -W error verify_federated_offline_rl_privacy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FederatedOfflineRlPrivacy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q federated offline RL privacy suites confirming horizon zCDP balance, exact U_b^2 = 4*H^2*N_m*U_Lambda scaling, and spectral concentrability C^* = 3
- Formalized 20 Init-only Lean 4.36.0 theorems including zcdp_horizon_composition, clipping_budget_sq_identity, and concentrability_lower_one (ALL_ZERO_BAD)
