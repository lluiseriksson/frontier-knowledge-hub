# Cycle #2087 — Multistep Bayesian Experimental Design Policy Lifting & Bellman Decomposition (`arXiv:2612.11654`)

- **Paper:** Tom Rossa, Sahel Iqbal, Tom Rainforth, *Beyond Terminal Objectives: Bayesian Experimental Design with Multistep Actions & Losses*, [`arXiv:2612.11654`](https://arxiv.org/abs/2612.11654) (`stat.ML`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_multistep_bed_policy_lifting.py`](./verify_multistep_bed_policy_lifting.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MultistepBedPolicyLifting.lean`](./lean/MultistepBedPolicyLifting.lean)

## Verified Core Results
1. **Multistep Expected Posterior Loss Decomposition (`eq:multistep-trajectory-loss`, `eq:bayes-multistep-efl-pointwise`):** Exact rational checks on `L_{ell, lambda} = sum_t lambda_t ell_t` over nested decision trees, proving exact equality `EFL_{lambda}(pi_d) = inf_{pi_a} E[L_{ell,lambda}]` for adapted multistep estimators and monotone bounds under temporal weights `lambda_t >= 0`.
