# Sweep #26219 — Accommodation versus mediation between groups in social networks: a sociowetting transition (`arXiv:2612.09640`, Cycle #2873)

- **Date:** 2026-12-10
- **Paper:** *Accommodation versus mediation between groups in social networks: a sociowetting transition*, `arXiv:2612.09640` (`Network Statistical Mechanics, Sociowetting Phase Transitions (cond-mat.stat-mech)`)
- **Contribution:** [#23638 — `contributions/2026-12-10_sociowetting_transition_networks/NOTE.md`](../contributions/2026-12-10_sociowetting_transition_networks/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26124` | **Verifier SHA-256:** `18046a8201a9f10a690e2d810fde7ad6a9888f6cfa0b34f5d56199e20233aea6`
- **Verification:** **CLEAN PASS** — `python -W error verify_sociowetting_transition.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SociowettingNetworks.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3-group simplex E-I bounds, strict Neumann triangle non-wet state, and critical wetting mediation p_BB=1/2, p_AB=p_CB=1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including wetting_mediation_balance_condition, ei_bounded_lower, and dyadic_sigma_equals_neg_ei_sum (ALL_ZERO_BAD)
