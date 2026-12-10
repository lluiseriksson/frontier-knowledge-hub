# Escaping Policy Contraction: Contraction-Aware PPO (CaPPO) for Stable Language Model Fine-Tuning (`arXiv:2612.08568`)

- **Cycle:** `#3269` | **Contrib:** `#25524` | **Sweep:** `#28395`
- **Opportunity ID:** `OPP-2026-12-10-28300`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_cappo_policy_contraction.py`](./verify_cappo_policy_contraction.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7556f89e51973029b9cf3a85a8eca6131837ddfb474ee77b4ea5d2622ef34828`
- **Lean 4.36.0 Module:** [`CappoPolicyContraction.lean`](./CappoPolicyContraction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact MGDA min-norm common descent g_hat = [1/2, 3/2] with <g_hat, g_r> = <g_hat, g_e> = ||g_hat||^2 = 5/2 > 0 (eq:mgda, eq:pareto-stationarity), clipped PPO surrogate bounds (eq:ppo), and clamped EMA entropy multiplier beta_next = 7/20 (eq:H, eq:Beta).

- Verified 3 exact-Q LLM RLHF suites confirming 2-gradient MGDA common-descent optimality 5/2, asymmetric PPO advantage clipping, and bounded entropy Lagrange updates
- Formalized 20 Init-only Lean 4.36.0 theorems including clip_advantage_neg_bound, ppo_clip_interval_width, and mgda_norm_nonneg (ALL_ZERO_BAD)
