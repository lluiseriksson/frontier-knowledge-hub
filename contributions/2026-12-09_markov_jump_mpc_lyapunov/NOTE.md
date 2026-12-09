# Data-Driven Model Predictive Control for Distributed Markov Jump Systems with Unknown Time-Varying Transition Probabilities (`arXiv:2612.10735`)

- **Cycle:** `#2452` | **Contrib:** `#20578` | **Sweep:** `#22684`
- **Opportunity ID:** `OPP-2026-12-09-22274`
- **Domain:** `Distributed Markov Jump MPC & Empirical Simplex Transitions (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_markov_jump_mpc_lyapunov.py`](./verify_markov_jump_mpc_lyapunov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b8d898f1ef12d661a6769bd4231633d4ed8cac1c3363df92402d05b68b7c0386`
- **Lean 4.36.0 Module:** [`lean/MarkovJumpMpcLyapunov.lean`](./lean/MarkovJumpMpcLyapunov.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies empirical transition simplex normalization N_pq/N_p, geometric Lyapunov growth bound V_{t+k} <= eta^k V_t, and convex row bounds.

- Verified 3 exact-Q empirical Markov simplex counts, multi-step Lyapunov eta^k growth envelope, and convex row expectation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including lyap_three_step_bound, convex_row_le_max, and emp_first_le_total (ALL_ZERO_BAD)
