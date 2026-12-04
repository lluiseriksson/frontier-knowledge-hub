# Sweep #4684 — On Gabriel's Convexity Theorem and Zeros in the Extended Selberg Class (`arXiv:2612.06113`, Cycle #310)

- **Date:** 2026-12-04
- **Author & Paper:** Kevin Smith, *On Gabriel's convexity theorem and zeros in the extended Selberg class*, `arXiv:2612.06113` (`math.NT` / `math.CV`)
- **Contribution:** [#4582 — `contributions/2026-12-04_gabriel_convexity_selberg_zeros/NOTE.md`](../contributions/2026-12-04_gabriel_convexity_selberg_zeros/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4707` | **Lemma ID:** `LEM-2026-12-04-333315670`
- **Verification:** Audit identified **3 quantitative findings / errata & repairs** (`F1`: line 177 inverted domain $\mu(a)/p$ vs $\mu(a)p$; `F2`: line 500 shifted domain $\alpha > 1$ vs $\alpha > 0$; `F3`: lines 917–920 `Theorem 2` $\liminf$-subsequence quantification gap with explicit monotone epoch counterexample) — pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`4 ms`, SHA-256 `594c6ddd4adbf337455ed22588a0cb5af0fea775c8450f7497e800fc6ccecf72`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Proof Audit Findings & Exact Repairs (`T7`–`T11`):** Constructed explicit monotone-in-$\beta$ divergence epoch witness ($F_{1/\alpha} = 1/2 < 1 = F_{1/\gamma}$ while $\liminf D_{1/\beta}/\log T = 0$ on $(\alpha,\gamma)$) exposing `Theorem 2` lines 917–920 $\liminf$-step gap (`F3`), and certified empty vs nonempty domains for inverted $\mu(a)/p$ on line 177 (`F1`) and $\alpha > 1$ on line 500 (`F2`).
2. **Weighted Gabriel Barrier & Projective Convexity (`T1`–`T6`, `T19`–`T20`):** Verified Binet/Wendel kernel bounds ($6u + u^3 > 6u$, $(1-\alpha p) \le 1$, total exponent weight $2p$) and exact projective weight transform $( \lambda x ) y + ( m y ) x = (\lambda + m) xy$ behind `Corollary 2`'s equivalence $g(1/p) \leftrightarrow p g(p)$.
3. **Extended Selberg Constellation & Thermodynamic Identities (`T12`–`T18`):** Certified `Hypothesis 3` critical-line slope $\sigma_p(1+p\alpha) = 1/2 - \alpha/d$, `Lemma 1`–`3` exponent bounds, functional equation involution $\mathcal{F}_\beta(\sigma) = \mathcal{F}_\beta(1-\sigma)$, and `Theorem 1` threshold $\ell(1/2) = 0$.
