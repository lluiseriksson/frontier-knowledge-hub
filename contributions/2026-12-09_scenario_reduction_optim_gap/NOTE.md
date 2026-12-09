# Iterative Decision-Based Scenario Reduction for Large-Scale Two-Stage Stochastic Programs (`arXiv:2612.10713`)

- **Cycle:** `#2464` | **Contrib:** `#20969` | **Sweep:** `#23140`
- **Opportunity ID:** `OPP-2026-12-09-22666`
- **Domain:** `Two-Stage Stochastic Programming & Decision-Based Scenario Reduction (math.OC)`
- **Python Verifier (`-W error`):** [`verify_scenario_reduction_optim_gap.py`](./verify_scenario_reduction_optim_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c7d8e9e9f4e4970c228d097ddf4b0ae7b9dc0a818ac7a06327cd4744bee1170f`
- **Lean 4.36.0 Module:** [`lean/ScenarioReductionOptimGap.lean`](./lean/ScenarioReductionOptimGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-stage inconvenience error bound 0 <= IE(R) = F_Omega(x_R) - F_Omega(x*) <= eps_R(x_R) + eps_R(x*), distortion bound <= 2*G_t(R), and probability conservation.

- Verified 3 exact-Q two-stage scenario reduction inconvenience error, basis representation error split, and cluster probability mass checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ie_evaluation_split, distortion_bound_ie, and convex_combo_residual_bound (ALL_ZERO_BAD)
