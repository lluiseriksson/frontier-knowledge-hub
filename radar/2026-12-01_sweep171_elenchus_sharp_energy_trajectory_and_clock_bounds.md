# Radar Sweep #171 — Exact $2\times$ Energy–Certificate & Quartic AM–GM Upgrades, $2.90\times$ Tighter Trajectory Radius, & Sharp Clock-Progress Bounds for `ELENCHUS` (`arXiv:2611.41731`)

- **Date:** 2026-12-01
- **Target:** Ilya Kuruzov, Alexander Vyguzov, Ivan Dorofeev, & Alexander Gasnikov, *Universal Restart-Free Proximal Acceleration with Upper and Lower Curvature Adaptation* (`arXiv:2611.41731`)
- **Contribution:** [`contributions/2026-12-01_elenchus-sharp-energy-trajectory-and-clock-bounds/NOTE.md`](../contributions/2026-12-01_elenchus-sharp-energy-trajectory-and-clock-bounds/NOTE.md)
- **Key Breakthroughs:**
  1. **Exact Optimal-Young $2\times$ Upgrade & 1D Quadratic Tightness (`Lemma 2`, `lem:energy-cert`):** Replaces $2s(1+a)$ with the exact sharp constant $C^*(a, s) = \frac{1 + s(1+a) + \sqrt{(s(1+a)-1)^2 + 4sa}}{2} < s(1+a) + 1$ ($2\times$ sharper as $a = \gamma/\mu_f \to \infty$, exact on 1D quadratics).
  2. **Exact Weighted AM–GM Upgrade for $p$-Uniform Convexity (`Lemma bi:model`):** Upgrades $m_S(s)$ by $\frac{p}{2}(\frac{2}{p-2})^{1-2/p}$, giving an exact **$2\times$ upgrade for quartics ($p = 4$)** and `1.89x` at $p = 3, 6$.
  3. **Uniform $1.50\times$ / Asymptotic $2\times$ Clock-Progress Upgrade (`Lemma 4`, `lem:progress-main`):** Proves $\theta_k > \frac{3}{4\sqrt{Q}}$ for all $Q \ge 4$ and $\theta_k \ge \frac{1}{\sqrt{Q+1/4}+1/2}$, cutting the asymptotic step horizon of `Theorems 1–2` in half.
  4. **$2.90\times$ Tighter Trajectory Radius $D_n$ & $2.73\times$ Smaller Local Ball $\mathcal{K}$ (`Lemma 3` & `Theorem 3(iii)`):** Sharpens $T_n \le 2R^2 + S_n$, $D_n \le 6R^2 + 2S_n$, and $S_n \le \frac{31}{100} D_n$ to slash $D_n$ from $\frac{320}{7}R^2$ to $\frac{300}{19}R^2$ (`2.90x`) and $T_n$ from $\frac{132}{7}R^2$ to $\frac{131}{19}R^2$ (`2.73x`), plus proves the exact minimality barrier $c \ge 8$ for `Appendix B.2` Step 3.
- **Verification:** Python `SHA256-16: db878643697de806` (`AST 0/0/0`), Lean 4.36.0 `ElenchusSharpBounds.lean` (6/6 theorems, 1 axiom-free, `< 2s`, `0 Classical.choice`).
