# Stochastic Volatility Models with Long Memory: A Comprehensive Review of Theory, Inference and Applications (`arXiv:2612.10246`)

- **Cycle:** `#2639` | **Contrib:** `#21874` | **Sweep:** `#24205`
- **Opportunity ID:** `OPP-2026-12-09-24110`
- **Domain:** `Statistics Applications, Stochastic Volatility & Long Memory (stat.AP)`
- **Python Verifier (`-W error`):** [`verify_stochastic_vol_long_memory_leverage.py`](./verify_stochastic_vol_long_memory_leverage.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5fb71870faf9b59399995ae503b8ce5fa8195c61fa426bb8350d5b7f022775c3`
- **Lean 4.36.0 Module:** [`lean/StochasticVolLongMemoryLeverage.lean`](./lean/StochasticVolLongMemoryLeverage.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies leverage Cholesky variance conservation, 2x2 PD determinant sigma^2*(1 - rho^2) >= 0, AR(1) stationarity gap, and long-memory exponent (-1 < 2d - 1 < 0).

- Verified 3 exact-Q Pythagorean Cholesky variance, stationary AR(1) log-volatility variance, and ARFIMA/LMSV exponent 2d - 1 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including chol_var_conservation, cov_det_pos, and long_mem_exp_upper (ALL_ZERO_BAD)
