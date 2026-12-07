# Sweep #14826 — Quadratic q-Supercongruences (`arXiv:2611.20776`, Cycle #1269)

- **Date:** 2026-12-07
- **Paper:** *Extensions of q-supercongruences arising from a quadratic summation of Gasper and Rahman*, `arXiv:2611.20776` (`math.NT`)
- **Contribution:** [#13863 — `contributions/2026-12-07_mu_zhong_q_supercongruences/NOTE.md`](../contributions/2026-12-07_mu_zhong_q_supercongruences/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14856` | **Lemma ID:** `LEM-2026-12-07-333316628`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`102/102` multi-prime F_P[q] & exact rational Q mod p^3/p^4 checks, SHA-256 `924e9278...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `924e9278`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified all four symbolic q-supercongruence levels across n = 3, 7, 11, 15 and 0 <= s <= (n-1)/6 over two 10-digit primes F_P[q], cleanly cancelling shared Phi_3(q)^2 factors at composite n = 15.
Confirmed exact q -> 1 rational Corollaries modulo p^3 and p^4 across all primes p == 3 (mod 4) up to p = 31 using exact Fraction arithmetic.
Formalized 20 zero-axiom Lean 4.36.0 theorems establishing q-bracket telescoping, summation index bounds, exponent step k^2+3k -> (k+1)^2+3(k+1), and exact cleared-denominator mod 27 / mod 81 checks.
