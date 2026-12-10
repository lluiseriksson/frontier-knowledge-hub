# Shapley Density: A Population Approach to Data Valuation (`arXiv:2612.09480`)

- **Cycle:** `#2935` | **Contrib:** `#24080` | **Sweep:** `#26726`
- **Opportunity ID:** `OPP-2026-12-10-26631`
- **Domain:** `Statistical ML & Cooperative Game Theory (stat.ML; cs.GT)`
- **Python Verifier (`-W error`):** [`verify_shapley_density.py`](./verify_shapley_density.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ad4916bcb072d43893f0a979f775c2d1d7a1bd02a77f88f0a34830fd4aaaf544`
- **Lean 4.36.0 Module:** [`ShapleyDensityValuation.lean`](./ShapleyDensityValuation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies spectral resolvent derivative expansions and log-substitution ODE weights, cooperative Shapley efficiency over n=4 ridge/synergy games, and penalized strong-convexity bounds thm:shape-learning.

- Verified 3 exact-Q suites covering resolvent geometric Taylor remainders, 24-permutation Shapley efficiency, and ridge strong-convexity bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including log_subst_quotient_num, shapley_two_player_efficiency, and strong_convexity_1d_cleared (ALL_ZERO_BAD)
