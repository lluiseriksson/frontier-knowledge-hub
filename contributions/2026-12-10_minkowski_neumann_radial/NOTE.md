# Existence and sharp asymptotics of positive radial solutions to an indefinite Minkowski-curvature Neumann problem (`arXiv:2612.08736`)

- **Cycle:** `#3220` | **Contrib:** `#25475` | **Sweep:** `#28346`
- **Opportunity ID:** `OPP-2026-12-10-28251`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_minkowski_neumann_radial.py`](./verify_minkowski_neumann_radial.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ba51fa6bf8f1d2964eb5c1b5f4c912a63ee33201aa4a0a893cf12c2c85f46d6d`
- **Lean 4.36.0 Module:** [`MinkowskiNeumannRadial.lean`](./MinkowskiNeumannRadial.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies radial Neumann slope bound |v'(r)| <= (r/n)||F||_inf eq:radial/eq:slope-bound, indefinite weight balance int b(r)g(v) = 0 eq:balance, and Minkowski sub-unit curvature threshold K = 4 eq:growth-threshold.

- Verified 3 exact-Q Minkowski PDE suites confirming balanced Neumann potential P(R)=0 with slope 1/6, zero sign-indefinite integral, and K=4 threshold
- Formalized 20 Init-only Lean 4.36.0 theorems including minkowski_gradient_sub_unit, radial_slope_bound_nonneg, and radial_integration_telescoping (ALL_ZERO_BAD)
