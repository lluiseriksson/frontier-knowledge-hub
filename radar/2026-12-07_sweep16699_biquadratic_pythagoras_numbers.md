# Sweep #16699 — Pythagoras Numbers py(X_{2,n})=2n+2 & Segre Extreme Rays (`arXiv:2612.06574`, Cycle #1362)

- **Date:** 2026-12-07
- **Paper:** *Pythagoras Numbers of Biquadratic Forms*, `arXiv:2612.06574` (`math.AG/math.OC`)
- **Contribution:** [#15622 — `contributions/2026-12-07_biquadratic_pythagoras_numbers/NOTE.md`](../contributions/2026-12-07_biquadratic_pythagoras_numbers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16729` | **Lemma ID:** `LEM-2026-12-07-333316721`
- **Verification:** **CLEAN PASS** — 780/780 exact Fraction Segre dimension, Hankel & Plucker-rank checks pass (SHA-256 `7d2bd82e60dce3763b82bb7b483c52c6593f5bf65577b345e874b7a6a9066132`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Theorem thm:IntroTheoremX2n formula py(X_{2,n}) = 2n+2 (n >= 3) against Proposition prop:DimBoundsPy binomial windows and extreme-ray Hankel inequality binom(1+r,2) <= 1 + 3*binom(n+1,2).
- Verified Theorem thm:IntroThmQP bounds 2(m+n-1) <= py(X_{m,n}) <= m(n+1)+1 and qp(X_{m,n}) <= 3+mn-(m+n) across [2..12]^2.
- Verified exact rational LDL^T Plucker-syzygy Gram compression (rank 4 -> rank 3 = py(X_{1,1})) plus 20 zero-axiom constructive Lean 4.36.0 theorems.
