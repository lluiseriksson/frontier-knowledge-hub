# Accommodation versus mediation between groups in social networks: a sociowetting transition (`arXiv:2612.09640`)

- **Cycle:** `#2873` | **Contrib:** `#23638` | **Sweep:** `#26219`
- **Opportunity ID:** `OPP-2026-12-10-26124`
- **Domain:** `Network Statistical Mechanics, Sociowetting Phase Transitions (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_sociowetting_transition.py`](./verify_sociowetting_transition.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=18046a8201a9f10a690e2d810fde7ad6a9888f6cfa0b34f5d56199e20233aea6`
- **Lean 4.36.0 Module:** [`SociowettingNetworks.lean`](./SociowettingNetworks.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies E-I homophily formula 1 - 2*p_JJ in [-1,1], dyadic interfacial tension sigma = -(EI_I + EI_J), Neumann stability triangles, and critical wetting equality 3*p_BB = 1 + p_AB + p_CB.

- Verified 3 exact-Q suites covering 3-group simplex E-I bounds, strict Neumann triangle non-wet state, and critical wetting mediation p_BB=1/2, p_AB=p_CB=1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including wetting_mediation_balance_condition, ei_bounded_lower, and dyadic_sigma_equals_neg_ei_sum (ALL_ZERO_BAD)
