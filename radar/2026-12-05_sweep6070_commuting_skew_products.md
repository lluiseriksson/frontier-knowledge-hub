# Sweep #6070 — Classification & Examples of Commuting Rational Skew Products (`arXiv:2612.06103`, Cycle #440)

- **Date:** 2026-12-05
- **Paper:** *Commuting Skew Products and Twisted Rational Maps*, `arXiv:2612.06103` (`math.DS`)
- **Contribution:** [#5894 — `contributions/2026-12-05_commuting_skew_products/NOTE.md`](../contributions/2026-12-05_commuting_skew_products/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6095` | **Lemma ID:** `LEM-2026-12-05-333315800`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `13c0321ca90d2d01055442b73f75246c800898cb4b0e28461d4ab7f7bc39015f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Symbolically verified split monomial (x^6, z^6/x), non-split Pell/T4-T5 monomial cocycle identities (deg 19), and bivariate commutation across 30 rational lattice points in Q(x,z).
Verified Dickson Laurent identity D_n(U+A/U, A) = U^n + A^n/U^n (n=1..6), D_2oD_3=D_6, deg-36 univariate Lattes commutation L_2oL_3=L_3oL_2, and Legendre curve j(2)=1728 != j(3)=21952/9.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering Pell identities, Dickson/skew degree laws, Theorem A/B cocycle associativity, Galois cover <= 12, and Legendre non-isotriviality.
