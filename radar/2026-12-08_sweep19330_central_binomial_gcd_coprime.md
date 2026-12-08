# Sweep #19330 — The Greatest Common Divisor of Central Binomial Coefficients Coprime to n (`arXiv:2612.11603`, Cycle #1768)

- **Date:** 2026-12-08
- **Paper:** *The Greatest Common Divisor of Central Binomial Coefficients Coprime to n*, `arXiv:2612.11603` (`Elementary & Analytic Number Theory (math.NT, math.CO)`)
- **Contribution:** [#17939 — `contributions/2026-12-08_central_binomial_gcd_coprime/NOTE.md`](../contributions/2026-12-08_central_binomial_gcd_coprime/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19360` | **Verifier SHA-256:** `d4936651bcf1387a936ca94bfb9194aa4e8fd3272c2a855d17d9d5a2f44c90e0`
- **Verification:** **CLEAN PASS** — `python -W error verify_central_binomial_gcd_coprime.py` -> `CHECKS=218`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CentralBinomialGcdCoprime.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified gcd B(n) == p(n) and Granville bound b(n) <= n/4 for all 2 <= n <= 120, Kummer no-borrow digit criterion up to n=99, rad(gcd B_1(n)) = rad(np) for odd n, and n = 2^r+2 (r=5..7)
- Formalized 20 Init-only Lean 4.36.0 theorems for central band width identity n - 2*(n - pe) = 2*pe - n, coprime valuation bounds, and 2-adic extra powers (ALL_ZERO_BAD)
