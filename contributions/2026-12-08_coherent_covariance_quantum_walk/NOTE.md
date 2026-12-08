# Coherent covariance-scaled quantum random walks on an adaptive mesh (`arXiv:2612.11699`)

- **Cycle:** `#2019` | **Contrib:** `#18530` | **Sweep:** `#20026`
- **Opportunity ID:** `OPP-2026-12-08-20056`
- **Domain:** `Quantum Monte Carlo & Adaptive Random Walks (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_coherent_covariance_quantum_walk.py`](./verify_coherent_covariance_quantum_walk.py) — `CHECKS=22`, `OVERALL: ALL PASS`, `CERT_SHA256=a748ebf7106e8f54a56ee692680827bf797179b1659d777476f0945a087bf2aa`
- **Lean 4.36.0 Module:** [`lean/CoherentCovarianceQuantumWalk.lean`](./lean/CoherentCovarianceQuantumWalk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies outer-product covariance pair-difference identity 1/(N-1) sum (x_i - mu)(x_i - mu)^T = 1/(N(N-1)) sum_{a<b} (x_a - x_b)(x_a - x_b)^T and ternary coin matching.

- Verified 22 exact-Q sample covariance vs pairwise-difference matrix identities, pair-sum ternary coin moments, single-pair variance matching, and mod-2^b unitaries
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_cov_two_diag, ternary_coin_zero_mean, and history_telescoping_diff (ALL_ZERO_BAD)
