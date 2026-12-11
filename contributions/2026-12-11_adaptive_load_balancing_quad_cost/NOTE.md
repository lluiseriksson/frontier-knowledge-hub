# Adaptive Load Balancing with Quadratic Cost: Extended Version (`arXiv:2612.17274`)

- **Cycle:** `#3507` | **Contrib:** `#27262` | **Sweep:** `#30413`
- **Opportunity ID:** `OPP-2026-12-11-30318`
- **Domain:** `Systems and Control (eess.SY); Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_adaptive_load_balancing_quad_cost.py`](./verify_adaptive_load_balancing_quad_cost.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7443592ed6c80fc30f01614a1f78373e958d49d50b29cd91b1b4b9d858583368`
- **Lean 4.36.0 Module:** [`AdaptiveLoadBalancingQuadCost.lean`](./AdaptiveLoadBalancingQuadCost.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies adaptive load balancing (ALB) without persistent excitation: oblique projection pair identities Pi_{V1}^{V2} + Pi_{V2}^{V1} = I & Pi_1 Pi_2 = 0 (prop:LA:proj:props), Q-orthogonality complementarity, and constrained quadratic cost optimality on psi + W^perp.

- Verified 3 exact-Q adaptive-control suites confirming oblique projection idempotence/orthogonality and unique Q-orthogonal ALB optimum J(theta*) = 64/6
- Formalized 20 Init-only Lean 4.36.0 theorems including quadratic_cost_alb_optimality, q_orthogonality_zero_cross, and regressor_error_in_nonpe_kernel (ALL_ZERO_BAD)
