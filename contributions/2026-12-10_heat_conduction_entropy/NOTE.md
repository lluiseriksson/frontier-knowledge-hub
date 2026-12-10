# Universality and classification of heat conduction equations (`arXiv:2612.08938`)

- **Cycle:** `#3143` | **Contrib:** `#25033` | **Sweep:** `#27824`
- **Opportunity ID:** `OPP-2026-12-10-27729`
- **Domain:** `Statistical Mechanics (cond-mat.stat-mech; cond-mat.other)`
- **Python Verifier (`-W error`):** [`verify_heat_conduction_entropy.py`](./verify_heat_conduction_entropy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cf9be079611b032d8e69da97486714b7c5d9427abbfd9d84cfc737c3da6ff59c`
- **Lean 4.36.0 Module:** [`HeatConductionEntropy.lean`](./HeatConductionEntropy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies non-equilibrium entropy depression s(e,y,Y) <= s_eq(e) stat_eos, Onsager PSD entropy production Sigma >= 0 sprod/Onsgen, and additive heat flux balance q = q_F + q_y en_bal.

- Verified 3 exact-Q thermodynamic GENERIC suites confirming SPD non-equilibrium entropy deficit, 3x3 Onsager quadratic positivity, and stationary flux cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including specific_heat_pos, onsager_symmetry_exchange, and cattaneo_vernotte_relaxation (ALL_ZERO_BAD)
