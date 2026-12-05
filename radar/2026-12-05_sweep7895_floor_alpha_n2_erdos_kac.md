# Sweep #7895 — Distribution of Prime Factors of floor(alpha n^2) (`arXiv:2611.34913`, Cycle #553)

- **Date:** 2026-12-05
- **Paper:** *On the Distribution of Prime Factors of floor(alpha n^2)*, `arXiv:2611.34913` (`Probabilistic & Analytic Number Theory / Erdos-Kac / Exponential Sums`)
- **Contribution:** [#7627 — `contributions/2026-12-05_floor_alpha_n2_erdos_kac/NOTE.md`](../contributions/2026-12-05_floor_alpha_n2_erdos_kac/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7925` | **Lemma ID:** `LEM-2026-12-05-333315913`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=18297`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `aa39f2678bf7213d90f0dc0679fded5e5d80542fdc98c16c7d7dc9860a9e6936`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems formalizing rational floor quadratic splitting, exact discriminant mod formula, sqf>q criterion, carry floor dichotomy, universal Cauchy-Schwarz, CRT exponents, totient divisor sums, and Gaussian double-factorial identity
Verified 18,297 pure-stdlib exact Fraction/int checks across coprime rationals (5/6 dual mixture vs 7/3 single Gaussian), CRT mod p^k pair counts, fundamental discriminant Legendre agreement, and multiplicative totient sums
Dependency Audit Flag: Sec. 3.4 (character-sum.tex ll. 40-48, Prop. 3.4) conditions the irrational major-arc character sum on an unverified Quasi-Riemann Hypothesis claim (QuasiRH1112 / QuasiRH78); rational Thm. 3, Minor Arcs, and CRT/sieve lemmas are 100% unconditional
