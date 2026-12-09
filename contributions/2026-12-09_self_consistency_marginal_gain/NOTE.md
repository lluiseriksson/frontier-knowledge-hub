# Where Should the Next Sample Go? A Marginal-Gain Policy for Budgeted Self-Consistency (`arXiv:2612.10487`)

- **Cycle:** `#2557` | **Contrib:** `#21447` | **Sweep:** `#23678`
- **Opportunity ID:** `OPP-2026-12-09-23583`
- **Domain:** `Budgeted Self-Consistency, Marginal-Gain Bandits & LLM Inference (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_self_consistency_marginal_gain.py`](./verify_self_consistency_marginal_gain.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=41d30d1b267f0d0acf4377d7ae2e95fd832e57f05877028c71c405cd8cc2b4f7`
- **Lean 4.36.0 Module:** [`lean/SelfConsistencyMarginalGain.lean`](./lean/SelfConsistencyMarginalGain.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies marginal gain envelope |Delta_q| <= rho_q, monotone budget exhaustion slack B - (C_init + spent), and majority-vote tie-switch frontier.

- Verified 3 exact-Q marginal gain factorization envelope, budget slack feasibility, and majority-vote tie-switch frontier checks
- Formalized 20 Init-only Lean 4.36.0 theorems including marginal_gain_envelope, budget_step_monotone, and marginal_gain_lower (ALL_ZERO_BAD)
