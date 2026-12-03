# Sweep #674 — `arXiv:2612.02554` (`power_improvements_sharp`)

- **Date:** 2026-12-03
- **Paper:** Xiyu Hu, *"Power Improvements: Maxima of Sine Sums, the Circle and Divisor Problems, and Point-to-Point Geodesic Counting on Translation Surfaces"* ([arXiv:2612.02554](https://arxiv.org/abs/2612.02554))
- **Opportunity ID:** `OPP-2026-12-03-697`
- **Lemma Ledger ID:** `LEM-2026-12-03-14768`
- **Contribution:** [`contributions/2026-12-03_power_improvements_sharp/NOTE.md`](../contributions/2026-12-03_power_improvements_sharp/NOTE.md)
- **SHA-256 Certificate:** `469baae13bdc55e5202a39ba9aea25d034ca04c8c4d8df6bd8db83bd0cdc93b9`
- **Lean 4.36.0 Proof:** `20/20` theorems (`5.32s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Part I (`sine.tex`) Exponential Recovery Tightening & LP Duality:** Proved universally that `|L_y(z^m)| <= 3^h` (sharpening `9^h -> 3^h`, a `3^h`-factor base reduction in Prop. 6.1) and `sum 2^i C(kappa+i-1,i) <= 3^{r-1}` (sharpening `4^r -> 3^{r-1}` in eq. 6.6), plus exact 5-variable LP duality certifying `a <= -9/7` (`N^{4/7} / (log 2N)^{9/7}`).
2. **Part II (`circle.tex`) Universal $K$-Scale & Convex Optimality + Complete Rational Audit:** Proved closed-form $K$-scale recursion `e_1^{(K)} <= 9/16` universally for all `K >= 3` (with `K = 3` minimal and `(1/6, 5/18, 1/3)` unique optimum), piecewise-linear convex optimality of `d = a` at `p = 640/949` (`left_slope = -9/64`, `right_slope = +15/64`), and kernel-certified every single rational inequality in the `34/109`, `295/949`, and Corollary 11.2 proofs (0 discrepancies).
3. **Part III (`flat.tex`) Transfer LP Optimality & Unfolding Cauchy–Schwarz:** Proved exact LP optimum `min(b, 2*kappa/3, 1)`, strict 6-constraint feasibility of Hu's parameter schedule, universal `List Int` unfolding Cauchy–Schwarz, and the genus-2 3-square example (`> 40x` cross-product separation).
