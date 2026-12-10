# QUILL: Query-Induced Readout Leverage for Long-Context Cache Eviction (`arXiv:2612.08713`)

- **Cycle:** `#3229` | **Contrib:** `#25484` | **Sweep:** `#28355`
- **Opportunity ID:** `OPP-2026-12-10-28260`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_quill_cache_leverage.py`](./verify_quill_cache_leverage.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=82ef99aa8a4baffbde9428ddfd1f8e3eeeb9cf5d8cd34a9d285989652ece1f0a`
- **Lean 4.36.0 Module:** [`QuillCacheLeverage.lean`](./QuillCacheLeverage.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ridge leverage complement [H(H+lam I)^{-1}]_{ii} = 1 - lam[(H+lam I)^{-1}]_{ii} = 1/2 lem:loo, Schur complement atypicality residual 9/5 eq:capkv_factor, and readout leverage bound eq:readout_bound.

- Verified 3 exact-Q KV-cache eviction suites confirming ridge leverage complement, Schur complement atypicality 9/5, and bounded attention readout energy
- Formalized 20 Init-only Lean 4.36.0 theorems including readout_leverage_bound, schur_complement_gram_det, and ridge_leverage_complement (ALL_ZERO_BAD)
