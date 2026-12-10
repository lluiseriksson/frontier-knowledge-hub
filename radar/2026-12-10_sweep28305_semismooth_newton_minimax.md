# Sweep #28305 — Semismooth Newton Methods for Convex--Linear Minimax Optimization with Residual--Scaled Dual Face Correction (`arXiv:2612.08853`, Cycle #3179)

- **Date:** 2026-12-10
- **Paper:** *Semismooth Newton Methods for Convex--Linear Minimax Optimization with Residual--Scaled Dual Face Correction*, `arXiv:2612.08853` (`Optimization and Control (math.OC)`)
- **Contribution:** [#25434 — `contributions/2026-12-10_semismooth_newton_minimax/NOTE.md`](../contributions/2026-12-10_semismooth_newton_minimax/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28210` | **Verifier SHA-256:** `19e8e8fd10a43a9f9614393f19b92a6409c7b9fbd94120558041f4f1c388f902`
- **Verification:** **CLEAN PASS** — `python -W error verify_semismooth_newton_minimax.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SemismoothNewtonMinimax.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q semismooth-Newton suites confirming 3x3 HS face projection idempotence, non-singular det(J)=2 saddle solve, and active-box directional projection
- Formalized 20 Init-only Lean 4.36.0 theorems including primal_spd_hessian_quad, dual_projector_complement, and hs_projector_3x3_row1_idemp (ALL_ZERO_BAD)
