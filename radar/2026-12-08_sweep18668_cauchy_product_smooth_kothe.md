# Sweep #18668 — Spectra of Cauchy Product Operators on Finite-Type Kothe Spaces (`arXiv:2612.09230`, Cycle #1551)

- **Date:** 2026-12-08
- **Paper:** *Spectra and Dynamics of Cauchy Product Operators on Smooth Sequence Spaces of Finite Type*, `arXiv:2612.09230` (`Functional Analysis / Operator Theory & Frechet Sequence Spaces (math.FA)`)
- **Contribution:** [#17401 — `contributions/2026-12-08_cauchy_product_smooth_kothe/NOTE.md`](../contributions/2026-12-08_cauchy_product_smooth_kothe/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18698` | **Lemma ID:** `LEM-2026-12-08-333316910`
- **Verification:** **CLEAN PASS** — python -W error verify_cauchy_product_smooth_kothe.py -> CHECKS=154/154, OVERALL: ALL PASS; lean -DwarningAsError=true CauchyProductSmoothKothe.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `e0efb0655f9c5780c60b83b9d8d119c28ffa1ca66bd8a9eac6abb4550152efc0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q verification of lower-triangular Toeplitz homomorphism T_a T_b = T_{a*b}, commutativity, and two-sided formal power-series resolvent (T_theta - lam*I)^{-1} for lam != theta_1
Exact rational smooth Kothe G_1-matrix witness r_n = 1/(1 + 2^{-n}) verifying exact quadratic domination a_n(i) <= a_{n+2}(i)^2 across all coordinates
Exact nuclearity quotient test sup_i i*a_n(i)/a_m(i) < inf explaining why compact Cauchy product operators force nuclearity across all orders p in {0} U [1, inf]
