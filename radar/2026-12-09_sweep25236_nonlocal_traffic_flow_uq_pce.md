# Sweep #25236 — Uncertainty quantification for nonlocal traffic flow: Sensitivity analysis and polynomial chaos methods (`arXiv:2612.09910`, Cycle #2780)

- **Date:** 2026-12-09
- **Paper:** *Uncertainty quantification for nonlocal traffic flow: Sensitivity analysis and polynomial chaos methods*, `arXiv:2612.09910` (`Uncertainty Quantification & Conservation Laws, Nonlocal Traffic Flow (math.NA)`)
- **Contribution:** [#22800 — `contributions/2026-12-09_nonlocal_traffic_flow_uq_pce/NOTE.md`](../contributions/2026-12-09_nonlocal_traffic_flow_uq_pce/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25141` | **Verifier SHA-256:** `9f0495551bffa7a1483a5d1357657ba6b487f63dc2e01466cc234c4ab07aa919`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonlocal_traffic_uq.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonlocalTrafficFlowUQ.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering discrete Young L^1/L^inf flux conservation (mass 14/5), degree-3 Legendre PCE Parseval variance (577/5040), and Sobol ANOVA decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including fluxStep_periodic_3, pceVarCleared_mode1_floor, and youngConv_2term_monotone (ALL_ZERO_BAD)
