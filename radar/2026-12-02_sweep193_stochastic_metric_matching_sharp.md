# Frontier Radar — Sweep #193: Stochastic Online Metric Matching (`arXiv:2611.40856`)

- **Date:** 2026-12-02 (UTC)
- **Paper:** Chenglin Fan & Mingyu Kang, *"Constant Competitive Ratios for Stochastic Online Metric Matching"* (`arXiv:2611.40856`)
- **Contribution:** #180 (`contributions/2026-12-02_stochastic_metric_matching_sharp/`)
- **Opportunity ID:** `OPP-2026-12-02-217`
- **Status:** `RESOLVED_VERIFIED_LEAN_ZERO_CLASSICAL` (Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier `OVERALL: ALL PASS`, SHA-256 `286745392274c758...`; Lean 4.36.0 `12/12` theorems, `6/12` zero-axiom, `0 Classical.choice`, `3.48s`).

## Key Breakthroughs Delivered

1. **Exponential-to-Logarithmic Integral Collapse:** Using $H(t) \le \E[\OPT_\nu]$ collapses $\int_0^1 \min(B t^\alpha, 1)\,\frac{dt}{t} = (1 + \ln B)/\alpha$ vs. $B/\alpha$ — cutting Fan–Kang's canonical CR from **$700 \to 19.29$** (**$36.2\times$**) even on their unchanged $M_{1/3} = 114$!
2. **61x Competitive-Ratio Collapse Across All Models:** Combining halved Lemma 2.2 ($L(q) \le 4(q-1)R$, canceling the $\lceil\cdot\rceil$ $+1$ loss), self-contained random-walk Khintchine bound ($\E[|T_m|] \ge \frac{3}{4}\sqrt{m}$ for $m \ge 3$), cutoff-$1$ sharp convex dominance ($\kappa_\ell = (1-\delta_\ell)^{-1}$), and non-circular fixed-point closure ($M_{1/3} \le 83/10$) collapses:
   - Canonical Fair-Bias CR: **$700 \to 11.43 < 12$** (**$61.2\times$**),
   - Known i.i.d. finite metrics: **$1401 \to 24$** (**$58.4\times$**),
   - Unknown i.i.d. finite metrics: **$4201 \to 70$** (**$60.0\times$**),
   - Unknown i.i.d. arbitrary metrics: **$8403 \to 141$** (**$59.6\times$**).
3. **92x Collapse of Single-Match Theorem A.1 Constant:** Non-floor ceiling recursion $q' = \lceil q/64\rceil \le q/61$ ($q \ge 1281$) cuts Lemma A.2 $C_0: 886.81 \to 161$ ($5.51\times$); cutoff-$1$ fixed point cuts $C_1 = M_{1/2}: 5395.3 \to 63.7$ ($84.7\times$); optimal Bernoulli conversion $\theta^* = 1/3$ ($3\sqrt{3}/2$ vs. $2\sqrt{2}$) cuts Theorem A.1 $C: 43{,}163 \to \mathbf{469}$ (**$92.0\times$**!).
