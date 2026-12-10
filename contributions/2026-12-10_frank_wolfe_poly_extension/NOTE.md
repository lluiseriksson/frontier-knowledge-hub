# An extension of the Frank--Wolfe theorem (`arXiv:2612.08692`)

- **Cycle:** `#3236` | **Contrib:** `#25491` | **Sweep:** `#28362`
- **Opportunity ID:** `OPP-2026-12-10-28267`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_frank_wolfe_poly_extension.py`](./verify_frank_wolfe_poly_extension.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b7f40ee51616349346a69ea08f7c48aea6808f4a5760d1ea677dcc8e7b50a827`
- **Lean 4.36.0 Module:** [`FrankWolfePolyExtension.lean`](./FrankWolfePolyExtension.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal quadratic + coercive perpendicular polynomial splitting eq:longineq, additive directional linearity g(u+v) = h(u) + <a,v> eq:g-decomposition, and quartic coercivity growth lem:coerc.

- Verified 3 exact-Q polynomial optimization suites confirming quadratic+quartic convexity midpoint bound, directional additivity, and strict growth sequence [2, 5, 17, 65]
- Formalized 20 Init-only Lean 4.36.0 theorems including g_decomposition_additive, coercive_growth_strict, and midpoint_convexity_quartic (ALL_ZERO_BAD)
