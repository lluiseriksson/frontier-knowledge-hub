# Sweep #23710 — Tolerance-Aware Reservoir Property Prediction from Wireline Logs: Representation Complementarity, Decision Sensitivity, and Offline Transfer (`arXiv:2612.10411`, Cycle #2589)

- **Date:** 2026-12-09
- **Paper:** *Tolerance-Aware Reservoir Property Prediction from Wireline Logs: Representation Complementarity, Decision Sensitivity, and Offline Transfer*, `arXiv:2612.10411` (`Petrophysical Decision Optimization & Tolerance-Aware Utility (cs.LG, cs.AI)`)
- **Contribution:** [#21479 — `contributions/2026-12-09_reservoir_tolerance_utility/NOTE.md`](../contributions/2026-12-09_reservoir_tolerance_utility/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23615` | **Verifier SHA-256:** `83aaa091895646be441a5852057dd4e0b50057172455b9d98722293aa82a7219`
- **Verification:** **CLEAN PASS** — `python -W error verify_reservoir_tolerance_utility.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReservoirToleranceUtility.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q truncated tolerance utility monotonicity, 30/35/35 portfolio weight normalization, and 3-task MSE averaging checks
- Formalized 20 Init-only Lean 4.36.0 theorems including portfolio_weights_unit_hundred, portfolio_score_upper, and truncated_util_exact (ALL_ZERO_BAD)
