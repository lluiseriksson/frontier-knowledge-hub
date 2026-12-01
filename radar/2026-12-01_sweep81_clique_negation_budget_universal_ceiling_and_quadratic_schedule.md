# Radar Report — CLIQUE Circuit Complexity With a Logarithmic Negation Budget (`arXiv:2611.41792v1`)

- **Date:** 2026-12-01
- **Source:** Bruno Andrades, *Circuit complexity of $\operatorname{CLIQUE}$ with a logarithmic negation budget*, [`arXiv:2611.41792v1`](https://arxiv.org/abs/2611.41792v1)
- **Domain:** Boolean Circuit Complexity / Monotone Lower Bounds
- **Contribution Package:** `contributions/2026-12-01_clique-negation-budget-universal-ceiling-quadratic-schedule-and-tradeoff/NOTE.md`

## Key Verified Discoveries

1. **Sharp $\varepsilon = 1/m^2$ Telescoping (+1 Negation Gate) & $9/4$ Hoeffding Sharpening:**
   Upgrades `Claim 3.2` / `Lemma 2.1` from $2(2^{t+1}-1) \ge m$ to $2^{t+1} - 1 \ge m$ ($\forall m \ge 2$, +1 full negation gate), and midpoint thresholding improves `Lemma 3.1`'s Hoeffding exponent by exact factor $9/4$.
2. **Exact Zero-Calculus Universal Ceiling $m \cdot B \le 2\sqrt{R}$ of the Rao Pipeline:**
   Proves algebraically (via $v^2 - u^2 \le 2v(v-u)$) and confirms by exact DP that NO step schedule in the 1D vertex-chain Rao-matching pipeline can exceed $m \le 2\sqrt{R}/B$, establishing $\frac{1}{2}\log_2 n - \log_2\log_2 n + O(1)$ as an intrinsic ceiling of the pipeline.
3. **Constructive Integer-Square Quadratic Schedule (+2 Gates; +3 Combined) & Full $(k, s, t)$ Trade-Off:**
   The schedule $r_i = (K(i+c))^2$ ($K = \lceil B(c+1)/(2c+1) \rceil$) attains $(1-\varepsilon)\frac{2\sqrt{R}}{B}$ — $4(1-\varepsilon)\times$ Andrades's uniform schedule (`t: 3->6, 5->8, 7->10` at $R = 2^{20}, 2^{24}, 2^{28}$) — and generalizes Theorem 1.1 to $\log_2 \operatorname{Size}_t \operatorname{CLIQUE}(n, k) = \Omega(\sqrt{\min(k-1, n-k+1)}/2^t) - O(\log n)$ for all $\lfloor n/2 \rfloor \le k \le n - 2$.
4. **Verification:**
   - Python: `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 8c1c5aaf8828b514`, `OVERALL: ALL PASS` (`0.16s`).
   - Lean 4.36.0: `CliqueNegationBudgetSharp.lean` (4/4 theorems, `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2.25s`).
