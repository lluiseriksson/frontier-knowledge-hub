# Distributed Natural Policy Gradient Primal-Dual Methods for Constrained Multi-Agent Reinforcement Learning (`arXiv:2612.10422`)

- **Cycle:** `#2584` | **Contrib:** `#21474` | **Sweep:** `#23705`
- **Opportunity ID:** `OPP-2026-12-09-23610`
- **Domain:** `Constrained Multi-Agent RL, Natural Policy Gradient & Primal-Dual Methods (cs.LG, cs.MA)`
- **Python Verifier (`-W error`):** [`verify_distributed_cmdp_primal_dual.py`](./verify_distributed_cmdp_primal_dual.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e467f131c71007b7c6a502a5ec8ff408a2ddefcbbd2e8459dbafe04c33c78ae`
- **Lean 4.36.0 Module:** [`lean/DistributedCmdpPrimalDual.lean`](./lean/DistributedCmdpPrimalDual.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies distributed global CMDP constraint gap averaging, exact geometric discounted return bound, and Fisher-Bregman small-step threshold.

- Verified 3 exact-Q global constraint averaging, discounted geometric sum bound, and small-step contraction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including global_gap_two_agents, state_factor_coeff_pos, and cmdp_small_step_nonneg (ALL_ZERO_BAD)
