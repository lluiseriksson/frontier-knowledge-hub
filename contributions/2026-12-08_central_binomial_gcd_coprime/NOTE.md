# The Greatest Common Divisor of Central Binomial Coefficients Coprime to n (`arXiv:2612.11603`)

- **Cycle:** `#1768` | **Contrib:** `#17939` | **Sweep:** `#19330`
- **Opportunity ID:** `OPP-2026-12-08-19360`
- **Domain:** `Elementary & Analytic Number Theory (math.NT, math.CO)`
- **Python Verifier (`-W error`):** [`verify_central_binomial_gcd_coprime.py`](./verify_central_binomial_gcd_coprime.py) — `CHECKS=218`, `OVERALL: ALL PASS`, `CERT_SHA256=d4936651bcf1387a936ca94bfb9194aa4e8fd3272c2a855d17d9d5a2f44c90e0`
- **Lean 4.36.0 Module:** [`lean/CentralBinomialGcdCoprime.lean`](./lean/CentralBinomialGcdCoprime.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves gcd B(n) = p(n) via Kummer borrows, identifies rad(gcd B_1(n)) = rad(np), and characterizes extra p-adic valuation from digit domination and n = 2^r + 2 families.

- Verified gcd B(n) == p(n) and Granville bound b(n) <= n/4 for all 2 <= n <= 120, Kummer no-borrow digit criterion up to n=99, rad(gcd B_1(n)) = rad(np) for odd n, and n = 2^r+2 (r=5..7)
- Formalized 20 Init-only Lean 4.36.0 theorems for central band width identity n - 2*(n - pe) = 2*pe - n, coprime valuation bounds, and 2-adic extra powers (ALL_ZERO_BAD)
