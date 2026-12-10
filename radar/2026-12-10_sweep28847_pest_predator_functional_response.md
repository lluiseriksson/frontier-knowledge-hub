# Sweep #28847 — Some recent results on biological control models with pest-predator dependent functional response and additional food (`arXiv:2612.08546`, Cycle #3276)

- **Date:** 2026-12-10
- **Paper:** *Some recent results on biological control models with pest-predator dependent functional response and additional food*, `arXiv:2612.08546` (`Populations and Evolution (q-bio.PE)`)
- **Contribution:** [#25861 — `contributions/2026-12-10_pest_predator_functional_response/NOTE.md`](../contributions/2026-12-10_pest_predator_functional_response/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28752` | **Verifier SHA-256:** `5542800e6d7461011a8cc661f787b05d88a22ce8ef7dd96460e51e0860428d1f`
- **Verification:** **CLEAN PASS** — `python -W error verify_pest_predator_functional_response.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PestPredatorFunctionalResponse.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q mathematical-ecology suites confirming additional-food functional monotonicity, exact rational coexistence equilibrium (2, 1), and invariant quadrant boundaries
- Formalized 20 Init-only Lean 4.36.0 theorems including functional_response_denom_pos, additional_food_boosts_g, and equilibrium_predator_zero (ALL_ZERO_BAD)
