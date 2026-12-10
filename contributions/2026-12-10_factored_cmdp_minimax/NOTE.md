# A Minimax Theory for Strictly Feasible Reinforcement Learning in Factored CMDPs (`arXiv:2612.09261`)

- **Cycle:** `#3031` | **Contrib:** `#24546` | **Sweep:** `#27267`
- **Opportunity ID:** `OPP-2026-12-10-27172`
- **Domain:** `Machine Learning & Reinforcement Learning Theory (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_factored_cmdp.py`](./verify_factored_cmdp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=608d8b52a36a816df3900506096415f03e6bafb7d20f253f242df4aeb1b0fa14`
- **Lean 4.36.0 Module:** [`FactoredCMDPMinimax.lean`](./FactoredCMDPMinimax.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies factored transition distribution normalization over {0,1}^3 eq:transition-factorization, tightened empirical LP constraint safety Vhat_c <= b - B_c => V_c <= b eq:tightened-empirical-lp, Slater reward gap 2*B_r + 2*B_c/(zeta*(1-gamma)) eq:slater-reward-comparison, and sample target monotonicity eq:explicit-row-targets.

- Verified 3 exact-Q suites covering factored CMDP probability normalization, empirical safety tightening, and Slater comparison error ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including tightened_lp_safety, factored_prob_two_norm, and slater_gap_cleared_bound (ALL_ZERO_BAD)
