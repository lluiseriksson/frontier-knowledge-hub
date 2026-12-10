# Attainable limits for polynomial-like iterative equations with coalescing equal-modulus roots (`arXiv:2612.09856`)

- **Cycle:** `#2807` | **Contrib:** `#23197` | **Sweep:** `#25708`
- **Opportunity ID:** `OPP-2026-12-10-25613`
- **Domain:** `Classical Analysis & Functional Equations, Polynomial Iterative Equations (math.CA)`
- **Python Verifier (`-W error`):** [`verify_poly_iterative_limits.py`](./verify_poly_iterative_limits.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c3e61a9caca6d7efac49b1c74799c4036432936205ade0b2bafd8076d12a03cc`
- **Lean 4.36.0 Module:** [`lean/PolyIterativeLimits.lean`](./lean/PolyIterativeLimits.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies degree-(2d+1) coalescing-root kernel annihilation (k=0..4, m=5 -> 3645/4), secant slope bounds [17/6, 10/3], and Chebyshev divisibility F=(2/3)(1-X)^2.

- Verified 3 exact-Q suites covering order-5 binomial shift annihilation, secant slope containment, and Chebyshev T_0..T_5 endpoint identities
- Formalized 20 Init-only Lean 4.36.0 theorems including cheb_rec_3, profile_f_nonneg_scaled, and secant_bounds_trans (ALL_ZERO_BAD)
