# Sweep #30416 — Necessary and sufficient graphical conditions for front-door identification of interventional distributions (`arXiv:2612.17270`, Cycle #3510)

- **Date:** 2026-12-11
- **Paper:** *Necessary and sufficient graphical conditions for front-door identification of interventional distributions*, `arXiv:2612.17270` (`Statistics Theory (math.ST); Methodology (stat.ME)`)
- **Contribution:** [#27265 — `contributions/2026-12-11_front_door_identification_criterion/NOTE.md`](../contributions/2026-12-11_front_door_identification_criterion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30321` | **Verifier SHA-256:** `dcd0f204f3c2c11023ad82511b53404a64f83d303173df5315a6c74980f7eb44`
- **Verification:** **CLEAN PASS** — `python -W error verify_front_door_identification_criterion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrontDoorIdentificationCriterion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q causal-inference suites confirming FWL front-door agreement A=0, variance excess decomposition, and 2*|Z|+2 search complexity
- Formalized 20 Init-only Lean 4.36.0 theorems including tower_property_front_door_coeff, gaussian_cov_excess_nonneg, and reduction_search_bound_factor (ALL_ZERO_BAD)
