# Sweep #19882 — Information-Exploration Duality Under Identification: Sharp Regret Constants, Probe-Variance Scaling (`arXiv:2612.11287`, Cycle #1875)

- **Date:** 2026-12-08
- **Paper:** *Information-Exploration Duality Under Identification: Sharp Regret Constants, Probe-Variance Scaling*, `arXiv:2612.11287` (`Statistical Decision Theory & Sequential Regret (stat.ME)`)
- **Contribution:** [#18386 — `contributions/2026-12-08_information_exploration_duality_regret/NOTE.md`](../contributions/2026-12-08_information_exploration_duality_regret/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19912` | **Verifier SHA-256:** `a212128420570f38ea3b9b87deac9e570cb29dc8e7b4084c2995bbf927fba579`
- **Verification:** **CLEAN PASS** — `python -W error verify_information_exploration_duality_regret.py` -> `CHECKS=96`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InformationExplorationDualityRegret.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q dual AM-GM optimality surplus, strictly monotone H_{0,T}^4 = T/(T-1) finite-horizon multiplier convergence, and dyadic harmonic brackets
- Formalized 20 Init-only Lean 4.36.0 theorems for decreasing finite-T transition ratios, exact AM-GM duality balance, and harmonic block bounds (ALL_ZERO_BAD)
