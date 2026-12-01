# Radar Sweep #95 — Chaudhary–Khandelwal Golden-Ratio Spacings Modulo $p$ (`arXiv:2611.40197`)

- **Date:** 2026-12-01
- **Target:** Prashant Chaudhary & Kapil Khandelwal, *The golden ratio and the spacings of multiples modulo $p$* (`arXiv:2611.40197`)
- **Contribution:** [`contributions/2026-12-01_golden-spacings-log12-exceptional-set-binet-injectivity-and-metallic-means/NOTE.md`](../contributions/2026-12-01_golden-spacings-log12-exceptional-set-binet-injectivity-and-metallic-means/NOTE.md)
- **Key Breakthroughs:**
  1. **Unconditional $\Omega((\log X)^{12})$ Exceptional-Set Lower Bound (Open Problem 4 / Remark 7.3):** Upgrades the proved lower bound on $#\{2 \le p \le X : m(p) \le C_{\mathrm{g}} p^2\log p\}$ by 11 full powers of $\log X$ via exact $\mathbb{Q}(\sqrt{5})$ Binet transfer-matrix global continuant injectivity on $\mathcal{C}_{11}(28, 4)$ ($>8\times$ rational margin), exact isolated-digit-`2` defect $\delta_2 = 2\sum_{k\ge 1}(\Gamma(\tau, y_k)-\tau^2/10) + C_{\mathrm{g}}\log(\sqrt{5}/2) \in (0.0218809, 0.0218811)$, and effective $L_0=28$ Lipschitz decoupling ($c_{\mathrm{F}}+11\delta_2 + E_{\mathrm{decoup}} < -0.0003 < 0$, witnessed on 131-digit $p$).
  2. **Exact All-$a$ Metallic-Mean Family & Tight Lower Bound $1/4$ on `Theorem 5.2`:** $C_a = \frac{2a^3+3a^2+7a+6a\tau_a^{-1}}{12(a^2+4)\log\tau_a}$ and $\Delta_a = \frac{3a^2-a+6a\tau_a^{-1}}{12(a^2+4)} \uparrow 1/4$ (strictly $< 1/4$ for all $a \ge 1$), narrowing `Remark 5.3`/`Theorem 5.2` from $[0.1409, 121/288]$ to $[1/4, 121/288]$.
  3. **Clustered Defect Dichotomy & Lean 4 Engine:** Certifies $\delta(2) < \delta(2,2) < 2\delta(2) < \delta(2,1,2)$ and formalizes `Section 4.3` $P(n,s,c)$, `Corollary 4.8` Cauchy–Schwarz, $\mathbb{Z}[\phi]$ Binet identities, and cone box weights.
- **Verification:** Python `SHA256-16: 3baf31f20fd4fb86` (`3.07s`, `AST 0/0/0`), Lean 4.36.0 `GoldenSpacingsLog12Metallic.lean` (6/6 theorems, `4.55s`, `0 Classical.choice`, 2 axiom-free).
