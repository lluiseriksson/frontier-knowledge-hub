# Radar Sweep #109 — Burnette Fixed-Point-Free Involution Factorizations (`arXiv:2611.41850`)

- **Date:** 2026-12-01
- **Target:** Charles Burnette, *Fixed-point-free involution factorizations (and the permutations that admit them)* (`arXiv:2611.41850`)
- **Contribution:** [`contributions/2026-12-01_fpf-involution-spectral-gaps-sharp-quartiles-iqr-and-exact-moments/NOTE.md`](../contributions/2026-12-01_fpf-involution-spectral-gaps-sharp-quartiles-iqr-and-exact-moments/NOTE.md)
- **Key Breakthroughs:**
  1. **Universal Linear Spectral Gap Above the Median & Forbidden $2n-5$:** Proves unconditionally in Lean 4 that NO acme permutation in $\mathcal{E}_{2n}$ ($n \ge 7$) has $n < \mathrm{invol}^*(\sigma) < 2n - 6$ OR $\mathrm{invol}^*(\sigma) = 2n - 5$, extending `Prop. prop:low-factorization-counts` with exact $\mathbb{P}(X_n = 2n-6) = \frac{1}{32(n-3)^2 a_n}$ and $\mathbb{P}(X_n = 2n-4) = \frac{1}{16(n-2)^2 a_n} + \frac{\mathbf{1}_{\{n=8\}}}{1152 a_n}$ (unique sporadic $n=8$ collision $\{1,3,4\}$).
  2. **Sharp Lower Quartile Collapse ($Q_1 = Q_2 = n$ for $n \ge 11$) & Reentrant Upper Quartile / IQR Phase Transition:** Exact rational DP ($n \le 45$) discovers a non-monotonic reentrant dip where $\mathbb{P}(X_n \le 2n-4) > 3/4$ for $8 \le n \le 18$, dips strictly below $3/4$ on the exact 11-integer window $19 \le n \le 29$, and permanently re-enters at $n = 30$ (converging to $27/(16C) > 3/4$, locking $Q_3 = 2n - 4$ and $\mathrm{IQR} = n - 4$).
  3. **Exact Closed-Form First Moment $\mathbb{E}[X_n] = \binom{2n}{n}/(4^n a_n)$ & Rigorous Zero-Float Bracket $C \in (2.116463, 2.116469)$** certifying $25/12 < C < 9/4$ in Lean 4.
- **Verification:** Python `SHA256-16: 6aab912976921352` (`0.30s`, `AST 0/0/0`), Lean 4.36.0 `FPFInvolutionSpectralGaps.lean` (7/7 theorems, 1 axiom-free, `0 Classical.choice`).
