# Coupled Projective Accessibility for Average-Cost POMDPs (`arXiv:2612.09528`)

- **Cycle:** `#2920` | **Contrib:** `#23685` | **Sweep:** `#26266`
- **Opportunity ID:** `OPP-2026-12-10-26171`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_projective_pomdp.py`](./verify_projective_pomdp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d9bf59686c40ea771aaaa5c4e367f0d744f810454fa05c2cfaa7cefbff726d3c`
- **Lean 4.36.0 Module:** [`CoupledProjectivePOMDP.lean`](./CoupledProjectivePOMDP.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies projective belief overlap alpha(xi,zeta) and concave value span contraction lem:concavity, exact Bayesian POMDP belief filter normalization eq:filter, finite-horizon discounted span bounds eq:finite-span, and uniform accessibility scaling gamma = eta^3 prop:old-implies-new.

- Verified 3 exact-Q suites covering projective decomposition witnesses mu, Bayesian belief updates, and uniform discounted span bounds for beta in {1/2, 3/4, 9/10}
- Formalized 20 Init-only Lean 4.36.0 theorems including projective_span_contract_cleared, discount_denom_lower_bound, and finite_geom_sum_cleared (ALL_ZERO_BAD)
