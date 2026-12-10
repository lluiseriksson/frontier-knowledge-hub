# Sweep #27267 — A Minimax Theory for Strictly Feasible Reinforcement Learning in Factored CMDPs (`arXiv:2612.09261`, Cycle #3031)

- **Date:** 2026-12-10
- **Paper:** *A Minimax Theory for Strictly Feasible Reinforcement Learning in Factored CMDPs*, `arXiv:2612.09261` (`Machine Learning & Reinforcement Learning Theory (cs.LG)`)
- **Contribution:** [#24546 — `contributions/2026-12-10_factored_cmdp_minimax/NOTE.md`](../contributions/2026-12-10_factored_cmdp_minimax/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27172` | **Verifier SHA-256:** `608d8b52a36a816df3900506096415f03e6bafb7d20f253f242df4aeb1b0fa14`
- **Verification:** **CLEAN PASS** — `python -W error verify_factored_cmdp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FactoredCMDPMinimax.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering factored CMDP probability normalization, empirical safety tightening, and Slater comparison error ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including tightened_lp_safety, factored_prob_two_norm, and slater_gap_cleared_bound (ALL_ZERO_BAD)
