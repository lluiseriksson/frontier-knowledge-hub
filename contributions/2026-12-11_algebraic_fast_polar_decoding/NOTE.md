# Fast Polar Decoding: An Algebraic Approach (`arXiv:2612.17250`)

- **Cycle:** `#3525` | **Contrib:** `#27640` | **Sweep:** `#30876`
- **Opportunity ID:** `OPP-2026-12-11-30336`
- **Domain:** `Information Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_algebraic_fast_polar_decoding.py`](./verify_algebraic_fast_polar_decoding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f8735ce481be2f8ea7cfa5857271c21be4b93a21f1928e8a8d0902b7965e47dd`
- **Lean 4.36.0 Module:** [`AlgebraicFastPolarDecoding.lean`](./AlgebraicFastPolarDecoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies algebraic Boolean-polynomial polar decoding formulation over GF(2): Arikan Kronecker kernel involution G_n^2 = I_n, exact Type-V Boolean equivalence to X0*X1 + X0*X2 + X1*X2 (eq:F_Rep-SPC8), dual frozen vector k + k^perp = n (eq:dual_F), and 31% SC latency reduction.

- Verified 3 exact-Q coding-theory suites confirming GF(2) Kronecker involution, Type-V / SPC / Rep Boolean polynomial identities, and dual frozen rate sum
- Formalized 20 Init-only Lean 4.36.0 theorems including arikan_kernel_gf2_involutory, polar_dual_rate_sum_one, and latency_reduction_31_pct (ALL_ZERO_BAD)
