# Sweep #30898 — The numerical optimizer's ADAM (`arXiv:2612.17227`, Cycle #3547)

- **Date:** 2026-12-11
- **Paper:** *The numerical optimizer's ADAM*, `arXiv:2612.17227` (`Optimization and Control (math.OC)`)
- **Contribution:** [#27662 — `contributions/2026-12-11_noah_newton_adam_hessian/NOTE.md`](../contributions/2026-12-11_noah_newton_adam_hessian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30358` | **Verifier SHA-256:** `f5ab199797f8bc5a851ae925471235f797103ea048cc5eaae22319213654ed90`
- **Verification:** **CLEAN PASS** — `python -W error verify_noah_newton_adam_hessian.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NoahNewtonAdamHessian.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q numerical optimization suites confirming bias-corrected EMA weights, symmetric preconditioner coercivity, and n <= 3n - 2 <= n^2 scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including tridiagonal_nnz_le_dense_one, diag_nnz_le_tridiag, and finite_ema_coeff_sum_complement (ALL_ZERO_BAD)
