# CoSR: Memory-Efficient FP8 Training for Multitask Reinforcement Learning (`arXiv:2612.10972`)

- **Cycle:** `#2336` | **Contrib:** `#20072` | **Sweep:** `#22123`
- **Opportunity ID:** `OPP-2026-12-09-22153`
- **Domain:** `FP8 Stochastic Rounding & Multitask RL (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_cosr_stoch_round_frechet.py`](./verify_cosr_stoch_round_frechet.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=19fea8c95cfaa21b18b575e89e1dd95f8fe58bb351f3ec66f53f6c82a66cf8f6`
- **Lean 4.36.0 Module:** [`lean/CosrStochRoundFrechet.lean`](./lean/CosrStochRoundFrechet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bernoulli stochastic rounding variance bound 4*p*(u - p) <= u^2 and Frechet-Hoeffding covariance envelope kappa_-(p,q) <= 0 <= kappa_+(p,q).

- Verified 3 exact-Q FP8 stochastic rounding moments confirming variance <= h^2/4 and exact Frechet-Hoeffding covariance interval width
- Formalized 20 Init-only Lean 4.36.0 theorems including kappaPlusNum_nonneg, kappaMinusNum_nonpos, and srVar4_le_uSq (ALL_ZERO_BAD)
