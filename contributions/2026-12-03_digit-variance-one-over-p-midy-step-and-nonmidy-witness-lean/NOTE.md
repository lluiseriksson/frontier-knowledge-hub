# Variance of the Digits of 1/p in the General Case: Constructive Lean 4 Universal Midy Complementary Step, Centered Variance Law & Zero-Axiom [] Non-Midy 1/7 Base-2 Witness

- **Original Paper:** Kurt Girstmair, [arXiv:2612.04006](https://arxiv.org/abs/2612.04006)
- **Date (UTC):** 2026-12-03T05:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f4571840e17580d5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_digit_variance_one_over_p.py`](src/verify_digit_variance_one_over_p.py), [`lean/DigitVarianceOneOverP.lean`](lean/DigitVarianceOneOverP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kurt Girstmair ([arXiv:2612.04006](https://arxiv.org/abs/2612.04006), *The variance of the digits of `1/p` in the general case*) extends digit-variance formulas for the purely periodic base-`b` expansion of `1/p` (period `l = ord_p(b)`) from the classical symmetric regimes `l = (p - 1)/2^e` to the fully general case (including odd/non-Midy periods where `-1` is not a power of `b mod p`).

## Our Verified Contribution

1. **Universal Midy Complementary-Digit Step, Centered Variance Identity & Zero-Axiom `[]` Non-Midy Witness (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal Euclidean long-division Midy step for ALL primes/moduli `p >= 3` and bases `b >= 2`: complementary remainders `r_1 + r_2 = p` force `d_1 + d_2 = b - 1` AND `r_1' + r_2' = p` (certifying exact mean `(b - 1)/2` whenever `-1 in <b mod p>`); (b) exact centered variance pair identity `(2*d_1 - (b - 1))^2 + (2*d_2 - (b - 1))^2 = 2*(d_1 - d_2)^2`; and (c) **ZERO-AXIOM `[]`** exact contrast on `1/7`: base `2` (`ord_7(2) = 3`, `[0,0,1]`, mean `1/3 != 1/2`, variance `2/9` — non-Midy general case!) vs base `10` (`ord_7(10) = 6`, `[1,4,2,8,5,7]`, mean `9/2`, variance `25/4`).
2. **Exact Base-`b` Digit-Expansion, Remainder-Mean Conservation & Variance Audit (`p < 60, b in {2,3,5,10}`) (Python `0/0/0`):** Audits both Midy and non-Midy `(p, b)` pairs, certifying the universal identity `p * sum d_k == (b - 1) * sum r_k`, exact Midy symmetry iff `-1 in <b mod p>`, and exact rational variances.
