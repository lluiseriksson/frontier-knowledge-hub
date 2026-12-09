# HERA: High Effective Rank Adaptation via Kronecker-Structured Bases for Parameter-Efficient Fine-Tuning (`arXiv:2612.10249`)

- **Cycle:** `#2637` | **Contrib:** `#21872` | **Sweep:** `#24203`
- **Opportunity ID:** `OPP-2026-12-09-24108`
- **Domain:** `Machine Learning, Parameter-Efficient Fine-Tuning (cs.LG, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_hera_kronecker_rank_adaptation.py`](./verify_hera_kronecker_rank_adaptation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=af4b53059920328675ce183e2beb48702e03e3565610035c98049b9334ea0c7f`
- **Lean 4.36.0 Module:** [`lean/HeraKroneckerRankAdaptation.lean`](./lean/HeraKroneckerRankAdaptation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kronecker orthonormal factor identity R^T R = (R1^T R1) x (R2^T R2) = I, mixed-product law, and parameter-saving bound.

- Verified 3 exact-Q 4x4 Kronecker orthogonal matrix, mixed-product & trace multiplicativity, and Frobenius norm (104) invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kron_trace_multiplicative, param_saving_factored, and kron_saves_params (ALL_ZERO_BAD)
