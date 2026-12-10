# Semismooth Newton Methods for Convex--Linear Minimax Optimization with Residual--Scaled Dual Face Correction (`arXiv:2612.08853`)

- **Cycle:** `#3179` | **Contrib:** `#25434` | **Sweep:** `#28305`
- **Opportunity ID:** `OPP-2026-12-10-28210`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_semismooth_newton_minimax.py`](./verify_semismooth_newton_minimax.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=19e8e8fd10a43a9f9614393f19b92a6409c7b9fbd94120558041f4f1c388f902`
- **Lean 4.36.0 Module:** [`SemismoothNewtonMinimax.lean`](./SemismoothNewtonMinimax.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies HS minimal-face projector P^2 = P and R_K P = 0 eq:hs-jacobian, generalized saddle-point Newton Jacobian invertibility and exact linear solve eq:general-newton-matrix, and moving-face selector linearity eq:all-active-moving-selector.

- Verified 3 exact-Q semismooth-Newton suites confirming 3x3 HS face projection idempotence, non-singular det(J)=2 saddle solve, and active-box directional projection
- Formalized 20 Init-only Lean 4.36.0 theorems including primal_spd_hessian_quad, dual_projector_complement, and hs_projector_3x3_row1_idemp (ALL_ZERO_BAD)
