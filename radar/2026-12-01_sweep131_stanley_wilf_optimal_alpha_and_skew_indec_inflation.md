# Radar Sweep #131 — Strict Inequalities for Stanley–Wilf Limits (`arXiv:2611.38547`)

- **Date:** 2026-12-01
- **Source:** Miklós Bóna, *"Strict inequalities for Stanley–Wilf limits"* (`arXiv:2611.38547`, `math.CO`)
- **Opportunity ID:** `OPP-2026-12-01-153`
- **Contribution:** [`contributions/2026-12-01_stanley_wilf_optimal_alpha_and_skew_indec_inflation/NOTE.md`](../contributions/2026-12-01_stanley_wilf_optimal_alpha_and_skew_indec_inflation/NOTE.md)
- **Status:** **PROVED, VERIFIED & FORMALIZED** (exact zero-float Python `OVERALL: ALL PASS`, SHA-256 `1165411fcd6c6bc0113a4b42f380807477cc88ad517bafee3284fee06a651b3c`; Lean 4.36.0 `6/6` theorems, `2/6` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.55s` — **332/332 unbroken streak!**)

## Key Unconditional Sharpenings

1. **Optimal Cell-Ratio Master Inequality:** Jointly optimizing the $D:C$ cell ratio $\alpha = s/(z^{-1/2} - s)$ with inflation yields the exact algebraic cancellation $S(1/L) \le (1 - s/\sqrt{L})^2 \iff \sqrt{L} \ge s + \sqrt{L \cdot S(1/L)}$ for any skew-indecomposable inflation GF $S(z)$, replacing Bóna's degree-$(s+1)$ equation $\gamma_s^s(\gamma_s - 1) = (s+1)^{2(s+1)}$ by the universal quartic $(\sqrt{L}-s)^2(L-1) \ge L$ (strictly beating $\gamma_s$ for every real $s \ge 1$).
2. **Maximal Skew-Indecomposable $\Av(1\oplus\sigma^{(1)})$ Left-to-Right Minima Inflation:** Strictly generalizes `Lemma 5.1` from increasing permutations $\Av(21)$ to maximal $\Av(1\oplus\sigma^{(1)})$ with unique skew-sum recovery ($S_\sigma(z) = 1 - 1/A_{1\oplus\sigma^{(1)}}(z)$).
3. **Universal Catalan Cubic Upgrade of `Theorem 5.2`:** Since every direct-sum-indecomposable $\sigma^{(1)}$ of length $\ge 2$ contains $21$, $1\oplus\sigma^{(1)} \succeq 132$ universally, upgrading `Theorem 5.2` (zero extra hypotheses!) to the exact cubic $P_s(x) = 2s x^3 - (5s^2+1)x^2 + 4s^3 x - s^4 \ge 0$ (`x = \sqrt{L(1\oplus\sigma)}`), satisfying $Q_s(x) - P_s(x) = (x-s)^2((x-s)^2-1) > 0$ universally (`\gamma_s < \tilde{\gamma}_s < \hat{\gamma}_s` for all $s \ge 1$).
4. **Sharp Explicit Bounds:** $L(1324) \ge 9.4039916\dots$ (`+16.8%` more excess over $9$ vs Bóna's `9.3459834`), $L(14325) \ge 16.302079\dots$ via exact $\Av(1432)$ skew-indecomposable GF (`+18.0%` more excess over $16$ vs Bóna's `16.2559832`), and $L(132546) - L(124356) > 0.172$, $L(132546) > 25.842$ (quantifying `Corollary 6.3`).
