# Fixed-Point-Free Involution Factorizations (`arXiv:2611.41850`): Universal Linear Spectral Gaps Above the Median, Exact $n=8$ Sporadic Collision, & Sharp Reentrant Quartile / IQR Phase Transition

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code and Lean 4 formalization)
- **Target Reference:** Charles Burnette, *Fixed-point-free involution factorizations (and the permutations that admit them)* (`arXiv:2611.41850`).

---

## 1. Executive Summary & New Sharp Theorems

In `arXiv:2611.41850`, Burnette characterizes the bottom two values of $X_n = \invol^*(\sigma)$ on uniform acme permutations $\sigma \in \mathcal{E}_{2n}$ (`Proposition prop:low-factorization-counts`: $X_n = n - 1$ and $X_n = n$, with sporadic $n = 6$ collision $\{1, 2, 3\}$ of weight $1/288$) to prove that the unique median is $n$ for all $n \ge 4$ (`Theorem thm:sharp-median`). We extend this program well beyond the median, uncovering **universal linear spectral voids** and a **non-monotonic reentrant phase transition in the upper quartile $Q_3(X_n)$**:

1. **Universal Linear Spectral Gap Above the Median (`no_unit_part_spectral_gap`, `universal_linear_spectral_gap_above_median`):**
   Using the elementary product-sum identity $s_1 s_2 - (2(s_1 + s_2) - 4) = (s_1 - 2)(s_2 - 2) \ge 0$ ($\forall s_1, s_2 \ge 2$), we prove **unconditionally for every $n \ge 7$** in zero-`Classical.choice` Lean 4 that **no** acme permutation $\sigma \in \mathcal{E}_{2n}$ ever has
   $$n < \invol^*(\sigma) < 2n - 6.$$
   This creates an empty linear spectral void of width $n - 7$ immediately above the median $n$.

2. **Exact Next Two Spectral Levels, Forbidden Value $2n - 5$, & Unique $n = 8$ Sporadic Collision (`forbidden_value_2n_minus_5_all_ge_7`, `exact_sporadic_collisions_n6_n8`):**
   - For **every $n \ge 7$**, $X_n = 2n - 5$ is **impossible** ($\mathbb{P}(X_n = 2n - 5) = 0$, proved universally in Lean 4!).
   - Extending `Proposition prop:low-factorization-counts`, the exact 3rd and 4th smallest values for all $n \ge 7$ are:
     $$\mathbb{P}(X_n = 2n - 6) = \frac{1}{32(n-3)^2 a_n}, \qquad \mathbb{P}(X_n = 2n - 4) = \frac{1}{16(n-2)^2 a_n} + \frac{\mathbf{1}_{\{n=8\}}}{1152\,a_n},$$
     where $\{1, 3, 4\}$ ($1 + 3 + 4 = 8$, $1 \cdot 3 \cdot 4 = 12 = 2 \cdot 8 - 4$, weight $\frac{1}{2\cdot 18\cdot 32} = \frac{1}{1152}$) is the **unique sporadic collision** at $2n - 4$, mirroring Burnette's $\{1, 2, 3\}$ at $n = 6$.

3. **Sharp Lower Quartile Collapse ($Q_1 = Q_2 = n$ for $n \ge 11$) & Reentrant Upper Quartile / IQR Phase Transition:**
   - **Lower Quartile $Q_1(X_n)$:** Exact rational DP up to $n = 45$ certifies that $Q_1(X_n) = n - 1$ for $3 \le n \le 10$ ($\mathbb{P}(X_{10} = 9) \approx 0.25105 > 1/4$), and **$Q_1(X_n) = n = Q_2(X_n)$** (zero lower semi-IQR!) for $n \ge 11$ ($\mathbb{P}(X_{11} = 10) \approx 0.24547 < 1/4$, converging to $\frac{1}{2C} \approx 0.23624 < 1/4$).
   - **Reentrant Upper Quartile $Q_3(X_n)$ Transition:** Remarkably, $\mathbb{P}(X_n \le 2n - 4)$ is **non-monotonic** around $3/4$:
     - At $n = 7$: $\mathbb{P}(X_7 \le 8) > 3/4$, so $Q_3(X_7) = 8 = 2n - 6$.
     - For $8 \le n \le 18$: $\mathbb{P}(X_n \le 2n - 4) > 3/4$ (e.g., $n = 18: 0.75028$), so $Q_3(X_n) = 2n - 4$.
     - **Exact 11-integer dip window $19 \le n \le 29$:** $\mathbb{P}(X_n \le 2n - 4)$ dips strictly below $3/4$ (minimum $\approx 0.74773$ at $n = 21$; $n = 29: 0.74971 < 3/4$), causing $Q_3(X_n)$ to jump across the second linear spectral gap $(2n - 4, 3n - 12)$!
     - **Permanent re-entry at $n = 30$:** At $n = 30$, $\mathbb{P}(X_{30} \le 56) \approx 0.75065 > 3/4$ and rises monotonically toward $\frac{27}{16C} \approx 0.79732 > 3/4$ (while $\mathbb{P}(X_n \le 2n - 6) \to \frac{25}{16C} \approx 0.73826 < 3/4$), locking **$Q_3(X_n) = 2n - 4$** and **$\mathrm{IQR}(X_n) = n - 4$** for all $n \ge 30$.

4. **Exact Closed-Form First Moment Identity & Rigorous Zero-Float Rational Bracket for $C = \prod_{k \ge 1} \cosh(1/k)$:**
   - Certifies $\mathbb{E}[X_n] = \binom{2n}{n}/(4^n a_n)$ identically for $1 \le n \le 14$ (from $\sum_{\sigma \in \mathcal{E}_{2n}} \invol^*(\sigma) = ((2n-1)!!)^2$).
   - Proves in pure rational arithmetic $C \in (2.116465, 2.116466) \subset (2116/1000, 2117/1000)$, certifying all four asymptotic quartile bounds $25/12 < C < 9/4$ (`exact_asymptotic_quartile_inequalities` in Lean 4).

---

## 2. Verification Summary

- **Python verifier:** `src/verify_fpf_involution_spectral_gaps_and_quartiles.py` (`python -W error`, pure stdlib, AST audit `0/0/0`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 kernel:** `lean/FPFInvolutionSpectralGaps.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, 7/7 theorems `#print axioms`-audited).
