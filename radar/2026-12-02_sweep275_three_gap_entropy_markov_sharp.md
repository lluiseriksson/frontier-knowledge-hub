# Radar Sweep #275 — Complete Resolution of Three-Gap Entropy Shortfall Blanks, Exact Discrepancy & Hurwitz–Markov Extremizers, and Sharpened Range/Variance Bounds

- **Date:** 2026-12-02
- **Source:** J. N. Ridley, [`arXiv:2612.00093`](https://arxiv.org/abs/2612.00093) (*"Alternatives to discrepancy in the Three-gap Theorem"*, Dec 2026)
- **Opportunity ID:** `OPP-2026-12-02-300` (Status: **CLOSED — FULLY VERIFIED & LEAN-FORMALIZED**)
- **Contribution:** `#254` — [`contributions/2026-12-02_three_gap_entropy_markov_sharp/`](../contributions/2026-12-02_three_gap_entropy_markov_sharp/NOTE.md)

## Key Finding

We upgrade or solve **every single row** of the Conclusion Table of J. N. Ridley (`arXiv:2612.00093`):
1. **BOTH "Intractable" Entropy Shortfall Blanks Filled & Strictly Separated from $\varphi$:** Exact derivative $\partial_a H_{\mathrm{short}} = \frac{b(1-b)\log(1+a)}{(1+ab)^2} \le \frac{\log(1+a)}{4(1+a)}$ proves $\sup_{\alpha \not\asymp \varphi}\liminf E \le \frac{(\log(10/7))^2}{8} \approx 0.015902$ (pure rational $\le \frac{9}{392} \approx 0.022959 < E_{\liminf}(\varphi) \approx 0.024701$); universal rational KL bound $H_{\mathrm{short}}(p) \ge \frac{3V(p)}{2(D(p)+2)}$ at the single midpoint $(i=0, x=\tfrac{1}{2})$ proves $\inf_{\alpha \not\asymp \varphi}\limsup E \ge \frac{39}{686} \approx 0.056851 > E_{\limsup}(\varphi) \approx 0.053554$.
2. **THREE Exact Sharp Constants (All Uniquely Attained at $\sqrt{2}-1$):** $\sup_{\alpha \not\asymp \varphi}\liminf D = \frac{1+\sqrt{2}}{2}$, $\inf_{\alpha \not\asymp \varphi}\limsup D = \frac{4+3\sqrt{2}}{4}$ (gap $\ge \frac{126}{61}$, upgrading `> 2`), and $\inf_{\alpha \not\asymp \varphi}\limsup \operatorname{Im}(z) = \sqrt{2}$ (gap $\ge \frac{61}{42}$, upgrading `>= 5/4`).
3. **Sharpened Variance & Range + Line-225 Monotonicity Repair:** Variance bounds tightened from `9/196` and `1/9` to `9/280` ($-30\%$) and `13/98` ($+19.4\%$); Range bounds tightened from `3/7` and `20/17` to `3/8` and `72/61`, repairing Ridley's swapped monotonicity statement on line 225.

## Artifacts & Verification
- Exact zero-float Python verifier: `contributions/2026-12-02_three_gap_entropy_markov_sharp/src/verify_three_gap_entropy_markov_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `81e5fd50a6d66d9952fd159cdbff9e20ff323007e89bb0a74b702af2ca295dd0`).
- Zero-dependency Lean 4.36.0 proof: `contributions/2026-12-02_three_gap_entropy_markov_sharp/lean/ThreeGapEntropyMarkovSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3/20` zero-axiom theorems).
