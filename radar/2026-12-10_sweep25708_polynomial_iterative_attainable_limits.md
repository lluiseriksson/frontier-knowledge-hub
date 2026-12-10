# Sweep #25708 — Attainable limits for polynomial-like iterative equations with coalescing equal-modulus roots (`arXiv:2612.09856`, Cycle #2807)

- **Date:** 2026-12-10
- **Paper:** *Attainable limits for polynomial-like iterative equations with coalescing equal-modulus roots*, `arXiv:2612.09856` (`Classical Analysis & Functional Equations, Polynomial Iterative Equations (math.CA)`)
- **Contribution:** [#23197 — `contributions/2026-12-10_polynomial_iterative_attainable_limits/NOTE.md`](../contributions/2026-12-10_polynomial_iterative_attainable_limits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25613` | **Verifier SHA-256:** `c3e61a9caca6d7efac49b1c74799c4036432936205ade0b2bafd8076d12a03cc`
- **Verification:** **CLEAN PASS** — `python -W error verify_poly_iterative_limits.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PolyIterativeLimits.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering order-5 binomial shift annihilation, secant slope containment, and Chebyshev T_0..T_5 endpoint identities
- Formalized 20 Init-only Lean 4.36.0 theorems including cheb_rec_3, profile_f_nonneg_scaled, and secant_bounds_trans (ALL_ZERO_BAD)
