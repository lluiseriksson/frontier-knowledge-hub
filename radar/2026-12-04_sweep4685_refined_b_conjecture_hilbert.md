# Sweep #4685 — Refined $b$-Conjecture, Hurwitz Theory & Hilbert Schemes (`arXiv:2612.06115`, Cycle #311)

- **Date:** 2026-12-04
- **Author & Paper:** Sergey Mozgovoy (Trinity College Dublin), *Refined $b$-conjecture, Hurwitz theory and Hilbert schemes*, `arXiv:2612.06115` (`math.AG` / `math.CO`)
- **Contribution:** [#4583 — `contributions/2026-12-04_refined_b_conjecture_hilbert/NOTE.md`](../contributions/2026-12-04_refined_b_conjecture_hilbert/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4708` | **Lemma ID:** `LEM-2026-12-04-333315671`
- **Verification:** Clean pass audit — pure-stdlib zero-float exact Jack polynomial / equivariant localization verifier `OVERALL: ALL PASS` (`1261 ms`, SHA-256 `5e12298b3c11f20c2d5b96e8a3f55a84008bdbe36e8d5162b297fecb626e7f71`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Ab-Initio Jack Polynomial & Cup-Product Verification (`T1`–`T12`):** Reconstructed integral Jack symmetric functions $J_\la^{(\alpha)}$ for $n = 1..4$ in pure $\Q$, verified Ellingsrud–Str\o mme tangent-weight hook norm `j_la = c_la * c'_la` (`Lemma 2.3`), and confirmed via exact bivariate Lagrange reconstruction all $11$ cup-product structure constants $c_{\la\mu}^\nu(b,e) \in \Z[b,e]$ (`n = 2,3,4`) and $t_2 = -1$ matching–Jack equality (`Theorem 3.5`).
2. **Connected Correlators & Bipartite Reduction (`T13`–`T16`, `T18`):** Confirmed all $8$ bivariate connected correlators $h_{\la\mu\nu}(b,e) \in \Z[b,e]$ from $e \log Z_3$, $\bP^2$ localization factor $e = -t_1 t_2$ (`Theorem 3.4`), connected bipartite Betti exponent $b_1(\Gamma) = |E| - |V| + 1 \ge 0$ (`Lemma 3.6`), and `Lemma 3.8` factor count bound $\le \ell(\nu)$.
3. **Weighted $b$-Hurwitz Tautological Operator Realization (`T17`, `T19`–`T20`):** Verified `Theorem 4.2` across $78$ $(\mu,\nu,k,b)$ triples ($n = 2, 3$): $H_k^{G,b}(\mu,\nu) = (-1)^k \langle D_\mu, \mathcal{G}_k^\bullet D_\nu \rangle_{\bH}$.
