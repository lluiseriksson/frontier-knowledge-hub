# Sweep #28359 — A Structural Theory of Actor-Critic Decoupling in Federated Offline Reinforcement Learning (`arXiv:2612.08702`, Cycle #3233)

- **Date:** 2026-12-10
- **Paper:** *A Structural Theory of Actor-Critic Decoupling in Federated Offline Reinforcement Learning*, `arXiv:2612.08702` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25488 — `contributions/2026-12-10_federated_actor_critic_decoupling/NOTE.md`](../contributions/2026-12-10_federated_actor_critic_decoupling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28264` | **Verifier SHA-256:** `2c9317640a8bf4c792c9b52f8bfbb36d259d20ec25c4583b44c6d7db9fb5e5e1`
- **Verification:** **CLEAN PASS** — `python -W error verify_federated_actor_critic_decoupling.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FederatedActorCriticDecoupling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q federated RL suites confirming witness simplex normalization, inverse-variance optimality R^* = 1 < 11/9, and decoupled weight split (5/6, 1/6)
- Formalized 20 Init-only Lean 4.36.0 theorems including two_client_cauchy_schwarz_risk, witness_simplex_sum_one, and inverse_risk_weights_complement (ALL_ZERO_BAD)
