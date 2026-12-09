# Tolerance-Aware Reservoir Property Prediction from Wireline Logs: Representation Complementarity, Decision Sensitivity, and Offline Transfer (`arXiv:2612.10411`)

- **Cycle:** `#2589` | **Contrib:** `#21479` | **Sweep:** `#23710`
- **Opportunity ID:** `OPP-2026-12-09-23615`
- **Domain:** `Petrophysical Decision Optimization & Tolerance-Aware Utility (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_reservoir_tolerance_utility.py`](./verify_reservoir_tolerance_utility.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=83aaa091895646be441a5852057dd4e0b50057172455b9d98722293aa82a7219`
- **Lean 4.36.0 Module:** [`lean/ReservoirToleranceUtility.lean`](./lean/ReservoirToleranceUtility.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies truncated tolerance utility U_t in [0, 1], composite portfolio score S <= 100 from 30+35+35 weights, and 3-task MSE bounds.

- Verified 3 exact-Q truncated tolerance utility monotonicity, 30/35/35 portfolio weight normalization, and 3-task MSE averaging checks
- Formalized 20 Init-only Lean 4.36.0 theorems including portfolio_weights_unit_hundred, portfolio_score_upper, and truncated_util_exact (ALL_ZERO_BAD)
