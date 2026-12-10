# Sweep #26231 — On the Number of Prime Factors of a Polynomial (`arXiv:2612.09605`, Cycle #2885)

- **Date:** 2026-12-10
- **Paper:** *On the Number of Prime Factors of a Polynomial*, `arXiv:2612.09605` (`Analytic Number Theory Over Function Fields (math.NT)`)
- **Contribution:** [#23650 — `contributions/2026-12-10_polynomial_prime_factors_gf/NOTE.md`](../contributions/2026-12-10_polynomial_prime_factors_gf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26136` | **Verifier SHA-256:** `a915bd63e8ba128119825da08ddab65dcd78272098b1289619d6847ea13b0c48`
- **Verification:** **CLEAN PASS** — `python -W error verify_poly_prime_factors.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PolyPrimeFactorsGF.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact bivariate generating-function and Mobius suites covering sum_k pi_q(n,k) = q^n, degree-4 F_2[x] distribution [0, 6, 9, 1], and analytic majorant 12/5
- Formalized 20 Init-only Lean 4.36.0 theorems including witt_f2_deg1_to_4, euler_product_majorant_geom, and witt_sum_div_identity (ALL_ZERO_BAD)
