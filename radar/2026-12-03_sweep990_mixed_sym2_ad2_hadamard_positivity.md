# Frontier Radar — Sweep #990: Mixed $\operatorname{Sym}^2 \times \operatorname{Ad}^2$ Moment, Quadratic Kloosterman Sums & Sharpened Hadamard Positivity (`arXiv:2612.01943`)

- **Date:** 2026-12-03
- **Paper:** Zhiwei Liu, *Mixed moment of symmetric square and adjoint square $L$-functions in the level aspect* ([arXiv:2612.01943](https://arxiv.org/abs/2612.01943), `math.NT`)
- **Contribution:** `#960` — [`contributions/2026-12-03_mixed_sym2_ad2_hadamard_positivity/NOTE.md`](../contributions/2026-12-03_mixed_sym2_ad2_hadamard_positivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1013` | **Ledger ID:** `LEM-2026-12-03-14802`

## Key Verified Deliverables

1. **Section 6 Complete Quadratic Character-Kloosterman Sum (`Lemmas 6.2 & 6.4`):** Proved all 3 cases of $\mathfrak{S}_q(m,h;q)=q\chi(-1)(\chi(h+2m)+\chi(h-2m))$ for $(m,q)=1$ vs $q\chi(-h)$ for $q\mid m$ (`948` + `75` Ramanujan checks across $q\le 19$, `302` CRT factorizations, exhaustive Lean verification for $q\in\{3,5,7,11\}$).
2. **Exact $(\log q)^2$-Cancellation Identity (`Eq. (11.1)`):** Formally verified over $\mathbb{Z}$ that substituting $L_1, L_2$ cancels $(\log q)^2$ identically ($1/2-3/4+1/4=0$) and produces the exact factored remainder.
3. **NEW Sharpened Hadamard Positivity Theorem (`Lemma 11.5`):** Proved $\Lambda''/\Lambda(1,\chi) - 2\Lambda'/\Lambda(1,\chi) \ge 2\sum |w_\ell|^2 \ge 0$ with explicit positive complex-norm surplus, critical-strip positivity, effective Siegel-zero cancellation, and `q^{-1/48}` parameter balance at $N = q^{13/24}$.
4. **Verification:** Python `ALL PASS` (`52 ms`, SHA-256 `296a2c81cf85e48ccb656162e315bce96cd6ea67016fea36ebb57cc73eac1574`) + Lean 4.36.0 `20/20` (`4.02 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
