# The numerical optimizer's ADAM (`arXiv:2612.17227`)

- **Cycle:** `#3547` | **Contrib:** `#27662` | **Sweep:** `#30898`
- **Opportunity ID:** `OPP-2026-12-11-30358`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_noah_newton_adam_hessian.py`](./verify_noah_newton_adam_hessian.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f5ab199797f8bc5a851ae925471235f797103ea048cc5eaae22319213654ed90`
- **Lean 4.36.0 Module:** [`NoahNewtonAdamHessian.lean`](./NoahNewtonAdamHessian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies NOAH (Numerical Optimizer's ADAM with Hessian) exact linear algebra (eq:musig, eq:shifted-factor, eq:experiment-objective): exact EMA sum (1-alpha)*sum alpha^{k-j} = 1 - alpha^k, SPD coercion (R+R^T)/2 >= lambda I, and O(n) tridiagonal nnz bounds.

- Verified 3 exact-Q numerical optimization suites confirming bias-corrected EMA weights, symmetric preconditioner coercivity, and n <= 3n - 2 <= n^2 scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including tridiagonal_nnz_le_dense_one, diag_nnz_le_tridiag, and finite_ema_coeff_sum_complement (ALL_ZERO_BAD)
