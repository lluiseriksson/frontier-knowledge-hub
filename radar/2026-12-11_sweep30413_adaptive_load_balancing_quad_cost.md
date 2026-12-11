# Sweep #30413 — Adaptive Load Balancing with Quadratic Cost: Extended Version (`arXiv:2612.17274`, Cycle #3507)

- **Date:** 2026-12-11
- **Paper:** *Adaptive Load Balancing with Quadratic Cost: Extended Version*, `arXiv:2612.17274` (`Systems and Control (eess.SY); Optimization and Control (math.OC)`)
- **Contribution:** [#27262 — `contributions/2026-12-11_adaptive_load_balancing_quad_cost/NOTE.md`](../contributions/2026-12-11_adaptive_load_balancing_quad_cost/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30318` | **Verifier SHA-256:** `7443592ed6c80fc30f01614a1f78373e958d49d50b29cd91b1b4b9d858583368`
- **Verification:** **CLEAN PASS** — `python -W error verify_adaptive_load_balancing_quad_cost.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdaptiveLoadBalancingQuadCost.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q adaptive-control suites confirming oblique projection idempotence/orthogonality and unique Q-orthogonal ALB optimum J(theta*) = 64/6
- Formalized 20 Init-only Lean 4.36.0 theorems including quadratic_cost_alb_optimality, q_orthogonality_zero_cross, and regressor_error_in_nonpe_kernel (ALL_ZERO_BAD)
