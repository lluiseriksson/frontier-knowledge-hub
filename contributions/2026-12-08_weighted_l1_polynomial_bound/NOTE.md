# A weighted L^1 lower bound for polynomials (`arXiv:2612.11148`)

- **Cycle:** `#1906` | **Contrib:** `#18417` | **Sweep:** `#19913`
- **Opportunity ID:** `OPP-2026-12-08-19943`
- **Domain:** `Harmonic & Complex Analysis (math.CA)`
- **Python Verifier (`-W error`):** [`verify_weighted_l1_polynomial_bound.py`](./verify_weighted_l1_polynomial_bound.py) — `CHECKS=90`, `OVERALL: ALL PASS`, `CERT_SHA256=ec1b46db41947eb05eb7ba31d98e9d505c177b2b9577ecd0511c967faa264f74`
- **Lean 4.36.0 Module:** [`lean/WeightedL1PolynomialBound.lean`](./lean/WeightedL1PolynomialBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves ||p||_{L^1} >= ||R||_{L^1} whenever |a_j| >= b_j for palindromic extremal polynomials via Caratheodory-Fejer Toeplitz contractions ||T_d(c)|| <= 1 and nonnegative tan(pi H_*(z)/4) majorization.

- Verified exact Q tangent Taylor ODE coefficients through degree 9, nonnegativity & coefficient majorization |eta_k| <= alpha_k, Parseval L^2 lower bounds, and Toeplitz l2 contractions
- Formalized 20 Init-only Lean 4.36.0 theorems for palindromic mirror involutions n-(n-j)=j, signed majorization a*b <= x*y, and Parseval coefficient bounds (ALL_ZERO_BAD)
