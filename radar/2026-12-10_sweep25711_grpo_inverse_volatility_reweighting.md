# Sweep #25711 — One Order, One Vote: How GRPO's Reward Normalization Reweights an Execution Desk, Measured Exactly (`arXiv:2612.09851`, Cycle #2810)

- **Date:** 2026-12-10
- **Paper:** *One Order, One Vote: How GRPO's Reward Normalization Reweights an Execution Desk, Measured Exactly*, `arXiv:2612.09851` (`Quantitative Finance & RL Policy Optimization, GRPO Reweighting (q-fin.TR, cs.LG)`)
- **Contribution:** [#23200 — `contributions/2026-12-10_grpo_inverse_volatility_reweighting/NOTE.md`](../contributions/2026-12-10_grpo_inverse_volatility_reweighting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25616` | **Verifier SHA-256:** `2151e1e56559ae6b3f73991dbe7552953a2a4bd1e47a371c648370dd7de203ad`
- **Verification:** **CLEAN PASS** — `python -W error verify_grpo_reweighting.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GRPOOrderVote.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering GRPO scale invariance vs RLOO linearity, unbounded two-order relative cost excess formula, and exact 4th-order exploration moments
- Formalized 20 Init-only Lean 4.36.0 theorems including affine_center_invariance, desk_gap_nonneg, and moment4_symm_one_minus (ALL_ZERO_BAD)
