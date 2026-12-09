# Sweep #22684 — Data-Driven Model Predictive Control for Distributed Markov Jump Systems with Unknown Time-Varying Transition Probabilities (`arXiv:2612.10735`, Cycle #2452)

- **Date:** 2026-12-09
- **Paper:** *Data-Driven Model Predictive Control for Distributed Markov Jump Systems with Unknown Time-Varying Transition Probabilities*, `arXiv:2612.10735` (`Distributed Markov Jump MPC & Empirical Simplex Transitions (eess.SY)`)
- **Contribution:** [#20578 — `contributions/2026-12-09_markov_jump_mpc_lyapunov/NOTE.md`](../contributions/2026-12-09_markov_jump_mpc_lyapunov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22274` | **Verifier SHA-256:** `b8d898f1ef12d661a6769bd4231633d4ed8cac1c3363df92402d05b68b7c0386`
- **Verification:** **CLEAN PASS** — `python -W error verify_markov_jump_mpc_lyapunov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MarkovJumpMpcLyapunov.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q empirical Markov simplex counts, multi-step Lyapunov eta^k growth envelope, and convex row expectation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including lyap_three_step_bound, convex_row_le_max, and emp_first_le_total (ALL_ZERO_BAD)
