# Sweep #8350 — Mordell Heights & Exact Witness Transfer (`arXiv:2611.38234`, Cycle #569)

- **Date:** 2026-12-05
- **Paper:** *On the proof of the Diophantine singlefold-ness conjecture: Canonical Height Quotients and Exact Witness Transfer*, `arXiv:2611.38234` (`Number Theory / Hilbert's Tenth Problem / Diophantine Geometry & Canonical Heights`)
- **Contribution:** [#8066 — `contributions/2026-12-05_mordell_height_quotients_singlefold/NOTE.md`](../contributions/2026-12-05_mordell_height_quotients_singlefold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8380` | **Lemma ID:** `LEM-2026-12-05-333315929`
- **Verification:** **CLEAN PASS** — verify_mordell_height_quotients_singlefold.py + MordellHeightQuotientsSinglefold.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `dc45c224748aa13d75071263c0b9514d2c52f3c48b4ae6af568d853ba6d9c62f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified E: y^2=x^3-74 rational multiples -8G..8G and exact duplication numerator coprimality & bounds [A^4, 9A^4], plus orientation and K=10 height-window uniqueness for squaring and multiplication.
Checked Matiyasevich's shifted Pell quotient b^n = y_{n+1}(bu+1)//y_{n+1}(u) across b in {1,2,3}, false cutoff exclusion at (u=3, v=36 >= 25), and zero-float exponential scale margin 2^{491} < 206^{64} < 2^{492}.
Verified Theorem 6.3 binomial finite-difference symmetrization (72 j^2 exact), Cremona 389a1 transform, and rank-3 F_2 local-minimum counterexample across 468 exact checks and 20 constructive Lean 4.36.0 theorems.
