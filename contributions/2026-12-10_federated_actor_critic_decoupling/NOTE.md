# A Structural Theory of Actor-Critic Decoupling in Federated Offline Reinforcement Learning (`arXiv:2612.08702`)

- **Cycle:** `#3233` | **Contrib:** `#25488` | **Sweep:** `#28359`
- **Opportunity ID:** `OPP-2026-12-10-28264`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_federated_actor_critic_decoupling.py`](./verify_federated_actor_critic_decoupling.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2c9317640a8bf4c792c9b52f8bfbb36d259d20ec25c4583b44c6d7db9fb5e5e1`
- **Lean 4.36.0 Module:** [`FederatedActorCriticDecoupling.lean`](./FederatedActorCriticDecoupling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies witness occupancy simplices rho_1, rho_2 summing to 1 eq:witness_rho, optimal inverse-risk weights w_k^* = a_k^{-1}/sum a_j^{-1} KKT match R = 1 < 11/9 lem:projective, and decoupled actor/critic weight separation eq:witness_h.

- Verified 3 exact-Q federated RL suites confirming witness simplex normalization, inverse-variance optimality R^* = 1 < 11/9, and decoupled weight split (5/6, 1/6)
- Formalized 20 Init-only Lean 4.36.0 theorems including two_client_cauchy_schwarz_risk, witness_simplex_sum_one, and inverse_risk_weights_complement (ALL_ZERO_BAD)
