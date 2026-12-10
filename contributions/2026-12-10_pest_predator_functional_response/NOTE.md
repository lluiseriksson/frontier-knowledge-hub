# Some recent results on biological control models with pest-predator dependent functional response and additional food (`arXiv:2612.08546`)

- **Cycle:** `#3276` | **Contrib:** `#25861` | **Sweep:** `#28847`
- **Opportunity ID:** `OPP-2026-12-10-28752`
- **Domain:** `Populations and Evolution (q-bio.PE)`
- **Python Verifier (`-W error`):** [`verify_pest_predator_functional_response.py`](./verify_pest_predator_functional_response.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5542800e6d7461011a8cc661f787b05d88a22ce8ef7dd96460e51e0860428d1f`
- **Lean 4.36.0 Module:** [`PestPredatorFunctionalResponse.lean`](./PestPredatorFunctionalResponse.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies additional-food functional responses F = 2/7 <= G = 5/14 (eq:general_FR), exact coexistence equilibrium (x*, y*) = (2, 1) solving beta*G = d = 3/4 and logistic balance (eq:coexistence_equilibrium), and positive quadrant invariance (thm:1).

- Verified 3 exact-Q mathematical-ecology suites confirming additional-food functional monotonicity, exact rational coexistence equilibrium (2, 1), and invariant quadrant boundaries
- Formalized 20 Init-only Lean 4.36.0 theorems including functional_response_denom_pos, additional_food_boosts_g, and equilibrium_predator_zero (ALL_ZERO_BAD)
