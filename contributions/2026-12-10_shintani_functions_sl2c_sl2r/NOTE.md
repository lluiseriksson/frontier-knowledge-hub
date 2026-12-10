# Shintani functions on (SL_2(C),SL_2(R)) and their application (`arXiv:2612.09683`)

- **Cycle:** `#2856` | **Contrib:** `#23246` | **Sweep:** `#25757`
- **Opportunity ID:** `OPP-2026-12-10-25662`
- **Domain:** `Representation Theory & Automorphic Forms, Shintani Functions (math.RT)`
- **Python Verifier (`-W error`):** [`verify_shintani_sl2.py`](./verify_shintani_sl2.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b3b9c85408e57a0b551865596d836a952674bba30b01fed4e372d5d6c67b13f6`
- **Lean 4.36.0 Module:** [`ShintaniSL2CSL2R.lean`](./ShintaniSL2CSL2R.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies holomorphic Casimir eigenvalue factorizations 16*(Omega_1+-Omega_2) = (nu+-m-2)*(nu+-m+2), su(2) K-type Casimir invariance m*(m+2) across all weights, and Jacobi normalization c_1=8/7, c_2=6/7.

- Verified 3 exact-Q suites covering holomorphic Casimir splitting, finite-dimensional (m, q) parities, su(2) weight ladder, and Jacobi radial polynomial coefficients
- Formalized 20 Init-only Lean 4.36.0 theorems including casimir_plus_factors, casimir_minus_factors, and su2_casimir_constant_across_weights (ALL_ZERO_BAD)
