# Sweep #22123 — CoSR: Memory-Efficient FP8 Training for Multitask Reinforcement Learning (`arXiv:2612.10972`, Cycle #2336)

- **Date:** 2026-12-09
- **Paper:** *CoSR: Memory-Efficient FP8 Training for Multitask Reinforcement Learning*, `arXiv:2612.10972` (`FP8 Stochastic Rounding & Multitask RL (cs.LG)`)
- **Contribution:** [#20072 — `contributions/2026-12-09_cosr_stoch_round_frechet/NOTE.md`](../contributions/2026-12-09_cosr_stoch_round_frechet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22153` | **Verifier SHA-256:** `19fea8c95cfaa21b18b575e89e1dd95f8fe58bb351f3ec66f53f6c82a66cf8f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_cosr_stoch_round_frechet.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CosrStochRoundFrechet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q FP8 stochastic rounding moments confirming variance <= h^2/4 and exact Frechet-Hoeffding covariance interval width
- Formalized 20 Init-only Lean 4.36.0 theorems including kappaPlusNum_nonneg, kappaMinusNum_nonpos, and srVar4_le_uSq (ALL_ZERO_BAD)
