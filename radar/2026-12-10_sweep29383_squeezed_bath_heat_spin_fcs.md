# Sweep #29383 — How squeezing shapes the relations between heat, spin, and photocurrents in open quantum systems (`arXiv:2612.15480`, Cycle #3367)

- **Date:** 2026-12-10
- **Paper:** *How squeezing shapes the relations between heat, spin, and photocurrents in open quantum systems*, `arXiv:2612.15480` (`Quantum Physics (quant-ph); Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Statistical Mechanics (cond-mat.stat-mech)`)
- **Contribution:** [#26302 — `contributions/2026-12-10_squeezed_bath_heat_spin_fcs/NOTE.md`](../contributions/2026-12-10_squeezed_bath_heat_spin_fcs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29288` | **Verifier SHA-256:** `b9ce51439cbfbba412a233772169335155299246877d9055f254fe6bd47002dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_squeezed_bath_heat_spin_fcs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SqueezedBathHeatSpinFcs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q open quantum transport suites confirming Kirchhoff node conservation, Bogoliubov hyperbolic identity, and dark-pair photocurrent bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including kirchhoff_heat_spin_proportional, bogoliubov_hyperbolic_identity, and spin_current_antisymmetric (ALL_ZERO_BAD)
