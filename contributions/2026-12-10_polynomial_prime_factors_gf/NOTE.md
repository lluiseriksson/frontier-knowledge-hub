# On the Number of Prime Factors of a Polynomial (`arXiv:2612.09605`)

- **Cycle:** `#2885` | **Contrib:** `#23650` | **Sweep:** `#26231`
- **Opportunity ID:** `OPP-2026-12-10-26136`
- **Domain:** `Analytic Number Theory Over Function Fields (math.NT)`
- **Python Verifier (`-W error`):** [`verify_poly_prime_factors.py`](./verify_poly_prime_factors.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a915bd63e8ba128119825da08ddab65dcd78272098b1289619d6847ea13b0c48`
- **Lean 4.36.0 Module:** [`PolyPrimeFactorsGF.lean`](./PolyPrimeFactorsGF.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact bivariate generating function F(z,u) = prod_{d>=1} (1 + z*u^d/(1 - u^d))^{pi_q(d)} for omega(f) over F_q[x], Witt irreducible degree sums, and Euler product majorant 12/5.

- Verified 3 exact bivariate generating-function and Mobius suites covering sum_k pi_q(n,k) = q^n, degree-4 F_2[x] distribution [0, 6, 9, 1], and analytic majorant 12/5
- Formalized 20 Init-only Lean 4.36.0 theorems including witt_f2_deg1_to_4, euler_product_majorant_geom, and witt_sum_div_identity (ALL_ZERO_BAD)
