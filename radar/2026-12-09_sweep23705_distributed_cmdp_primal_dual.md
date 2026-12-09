# Sweep #23705 — Distributed Natural Policy Gradient Primal-Dual Methods for Constrained Multi-Agent Reinforcement Learning (`arXiv:2612.10422`, Cycle #2584)

- **Date:** 2026-12-09
- **Paper:** *Distributed Natural Policy Gradient Primal-Dual Methods for Constrained Multi-Agent Reinforcement Learning*, `arXiv:2612.10422` (`Constrained Multi-Agent RL, Natural Policy Gradient & Primal-Dual Methods (cs.LG, cs.MA)`)
- **Contribution:** [#21474 — `contributions/2026-12-09_distributed_cmdp_primal_dual/NOTE.md`](../contributions/2026-12-09_distributed_cmdp_primal_dual/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23610` | **Verifier SHA-256:** `0e467f131c71007b7c6a502a5ec8ff408a2ddefcbbd2e8459dbafe04c33c78ae`
- **Verification:** **CLEAN PASS** — `python -W error verify_distributed_cmdp_primal_dual.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DistributedCmdpPrimalDual.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q global constraint averaging, discounted geometric sum bound, and small-step contraction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including global_gap_two_agents, state_factor_coeff_pos, and cmdp_small_step_nonneg (ALL_ZERO_BAD)
