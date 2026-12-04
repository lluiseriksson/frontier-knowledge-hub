# Sweep #2873 — Exact $K_5$-Free Span $M_4(n)$, Non-Divisible Dyadic Turán Spans & New Odd Obstructions $M(3\cdot 2^k - 1) = W^*(n) - 1$ (`arXiv:2612.05310`)

- **Date:** 2026-12-04
- **Paper:** Yu-Chia Lin, *The Takagi Function and the Maximum Span of Interval Edge-Colorings*, `arXiv:2612.05310` (`math.CO`)
- **Contribution:** [#2798 — `contributions/2026-12-04_takagi_interval_coloring/NOTE.md`](../contributions/2026-12-04_takagi_interval_coloring/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2896` | **Lemma ID:** `LEM-2026-12-04-333315629`
- **Verification:** Pure-stdlib zero-float exact-`Fraction` Python verifier `OVERALL: ALL PASS` (`1621 ms`, SHA-256 `0f427f94a2e2160c44ed3de8ed0ba00410c8489986a757f47c435f0dffa530b5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).

## Key Advances
1. **NEW Theorem 1 (Exact $K_5$-Free Span $M_4(n)$ for ALL $n \ge 2$):** Solves the first non-divisible Turán case left open at line 707 of `arXiv:2612.05310`: $M_4(n) = \lfloor (3n-4)/2 \rfloor$ for ALL $n \ge 3$ ($M_4(2)=1$), via $4\mathcal{T}(1/4)=2$, $h(1/4)=1/16$, and pendant-edge attachment to even extremizers.
2. **NEW Theorem 2 (Infinite Non-Divisible Turán Families for $r = 2^q$ & $r = 3\cdot 2^k$):** Proves exact $h(2^{-q})=((q-2)2^{q-1}+1)/2^{2q}$, giving $M_{2^q}(m\cdot 2^{q-1}+1) = (2^q-1)m - q + 1$ for all $q \ge 2, m \ge q-1$, and $M_6(6m+1) = 10m-2$ for all $m \ge 1$.
3. **NEW Theorem 3 (Four New Exact Odd Orders Beyond $n=11$ in $n = 3\cdot 2^k - 1$):** Certifies $M(23)=38$, $M(47)=85$, $M(95)=180$, $M(191)=371$ (all $= W^*(n)-1$) via universal window $[2^k, 5\cdot 2^{k-1}-1]$ and analytic bounds $H_{\mathrm{rev}} \le nd/2 + 1$, $C(2^m)\le m2^{m-1}$, slope sum $= k+1$; plus full audit of Lemma 3.5 ($n\le 100$) & Theorem 5.1 profiles ($7\le g\le 61$).
