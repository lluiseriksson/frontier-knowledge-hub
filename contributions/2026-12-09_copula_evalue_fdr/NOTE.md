# Copula E-values for Conditional Independence, with Error Control on the Causal Skeleton (`arXiv:2612.10837`)

- **Cycle:** `#2396` | **Contrib:** `#20522` | **Sweep:** `#22628`
- **Opportunity ID:** `OPP-2026-12-09-22218`
- **Domain:** `Copula E-Values & e-BH Causal Skeleton FDR Control (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_copula_evalue_fdr.py`](./verify_copula_evalue_fdr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1f6e5d80082b5de52d8eeffcaded6b9c1ef5f127fa849a80372716db8b4a7c6b`
- **Lean 4.36.0 Module:** [`lean/CopulaEvalueFdr.lean`](./lean/CopulaEvalueFdr.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies e-BH false discovery bound FDR <= q*|N|/m <= q and doubly-robust copula score product bias errX*errY = 0.

- Verified 3 exact-Q e-BH step-up FDR bound, doubly-robust rank-score expectation, and PIT uniformity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including ebhCheck_nonneg_of_le, fdrNum_le_q_m, and evalue_mul_step_ge_one (ALL_ZERO_BAD)
