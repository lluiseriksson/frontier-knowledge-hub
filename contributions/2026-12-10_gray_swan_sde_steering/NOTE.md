# Test-time steering of AI models to out-of-distribution gray-swan extremes (`arXiv:2612.09432`)

- **Cycle:** `#2960` | **Contrib:** `#24105` | **Sweep:** `#26751`
- **Opportunity ID:** `OPP-2026-12-10-26656`
- **Domain:** `Atmospheric Physics & Generative Steering (physics.ao-ph; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_gray_swan_steering.py`](./verify_gray_swan_steering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=26edc6fb80c421db00fe1866b6b32b4f2761622638516708f6bc20745e76f86c`
- **Lean 4.36.0 Module:** [`GraySwanSDESteering.lean`](./GraySwanSDESteering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies residual ANOVA orthogonality R = N + E eq:noise, Onsager-Machlup discrete trajectory action positivity eq:om, and convex Hakim steering optimality J(x0) - J(x*) = (g^2 + kappa)(x0 - x*)^2 eq:hakim.

- Verified 3 exact-Q suites covering centered conditional-nudge orthogonality, Onsager-Machlup path action, and exact Hakim quadratic minimizers
- Formalized 20 Init-only Lean 4.36.0 theorems including residual_orthog_split_two, hakim_convexity_expansion, and hakim_minimizer_nonneg (ALL_ZERO_BAD)
