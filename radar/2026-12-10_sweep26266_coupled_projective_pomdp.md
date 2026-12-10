# Sweep #26266 — Coupled Projective Accessibility for Average-Cost POMDPs (`arXiv:2612.09528`, Cycle #2920)

- **Date:** 2026-12-10
- **Paper:** *Coupled Projective Accessibility for Average-Cost POMDPs*, `arXiv:2612.09528` (`Optimization and Control (math.OC)`)
- **Contribution:** [#23685 — `contributions/2026-12-10_coupled_projective_pomdp/NOTE.md`](../contributions/2026-12-10_coupled_projective_pomdp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26171` | **Verifier SHA-256:** `d9bf59686c40ea771aaaa5c4e367f0d744f810454fa05c2cfaa7cefbff726d3c`
- **Verification:** **CLEAN PASS** — `python -W error verify_projective_pomdp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoupledProjectivePOMDP.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering projective decomposition witnesses mu, Bayesian belief updates, and uniform discounted span bounds for beta in {1/2, 3/4, 9/10}
- Formalized 20 Init-only Lean 4.36.0 theorems including projective_span_contract_cleared, discount_denom_lower_bound, and finite_geom_sum_cleared (ALL_ZERO_BAD)
