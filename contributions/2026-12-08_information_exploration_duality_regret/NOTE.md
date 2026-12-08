# Information-Exploration Duality Under Identification: Sharp Regret Constants, Probe-Variance Scaling (`arXiv:2612.11287`)

- **Cycle:** `#1875` | **Contrib:** `#18386` | **Sweep:** `#19882`
- **Opportunity ID:** `OPP-2026-12-08-19912`
- **Domain:** `Statistical Decision Theory & Sequential Regret (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_information_exploration_duality_regret.py`](./verify_information_exploration_duality_regret.py) — `CHECKS=96`, `OVERALL: ALL PASS`, `CERT_SHA256=a212128420570f38ea3b9b87deac9e570cb29dc8e7b4084c2995bbf927fba579`
- **Lean 4.36.0 Module:** [`lean/InformationExplorationDualityRegret.lean`](./lean/InformationExplorationDualityRegret.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives rate-optimal tapered exploration schedule v_t = a^*/sqrt(t) attaining sharp sqrt(2) c sqrt(T) regret and finite-T phase transition H_{0,T} = H_0 (T/(T-1))^{1/4}.

- Verified exact Q dual AM-GM optimality surplus, strictly monotone H_{0,T}^4 = T/(T-1) finite-horizon multiplier convergence, and dyadic harmonic brackets
- Formalized 20 Init-only Lean 4.36.0 theorems for decreasing finite-T transition ratios, exact AM-GM duality balance, and harmonic block bounds (ALL_ZERO_BAD)
