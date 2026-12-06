# Sweep #14352 — Cui-Yang (arXiv:2611.25794): Distribution of Binomial Coefficient GCDs gcd(n, C(n, k)) (`arXiv:2611.25794`, Cycle #1240)

- **Date:** 2026-12-06
- **Paper:** *The distribution of greatest common divisors of binomial coefficients and their upper indices*, `arXiv:2611.25794` (`math.NT`)
- **Contribution:** [#13409 — `contributions/2026-12-06_cui_yang_binomial_gcd_distribution/NOTE.md`](../contributions/2026-12-06_cui_yang_binomial_gcd_distribution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14382` | **Lemma ID:** `LEM-2026-12-06-333316599`
- **Verification:** **CLEAN PASS** — verify_cui_yang_binomial_gcd_distribution.py PASS 6375/6375 + CuiYangBinomialGcd.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `3fadd7bb59f15412eac53641f45fbbe46fb61da3050f24386bec235a7c2c92e4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified S_1(x) = 2*floor(x) and exact Eq. (2.1) binomial GCD reduction across d = 2..8, n = 1..120 (zero counterexamples).
Confirmed exact Kummer carry indicator F(t) in {0,1}, complement symmetry F(1-t)=1-F(t), interval identity on I_d, Legendre valuation sum over p in {2,3,5,7}, and Lemma 3.1 digit-block density lower bound.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for S_1 recurrence, I_d denominator scaling, digit-block half-density bound, floor-sum carry bounds [0,1], and periodicity shift.
