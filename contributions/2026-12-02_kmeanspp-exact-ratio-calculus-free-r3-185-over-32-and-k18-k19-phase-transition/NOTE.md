# Exact Approximation Ratio of $k$-means++: Calculus-Free $R_3 = 185/32$ Proof, Exact Hub/Reservoir Recurrences, and Independent Certification of the $k = 18 \leftrightarrow 19$ Phase Transition

## Original Author Attribution & Provenance

- **Source paper:** Aravind Reddy (IIT Madras), *"The Exact Approximation Ratio of $k$-means++"*, [arXiv:2611.14573v3](https://arxiv.org/abs/2611.14573) (2026).
- **Original author's core theorem (strictly credited to Aravind Reddy):**
  - Complete determination of the exact worst-case expected approximation ratio $R_k$ of $k$-means++ for every $k \ge 1$, discovering the sharp phase transition at $k = 19$: $R_k = 2 H_{k-1} + 2$ for all $k \ge 19$ (reservoir simplex wins), while for $2 \le k \le 18$, $R_k = J_k = \sup_{p>0} G_{k-2}(p) > 2 H_{k-1} + 2$ (hub outlier wins), with $R_2 = 5$ and $R_3 = 185/32$, accompanied by a full Lean 4 formalization in the paper's ancillary files.

## Our Independent Zero-Dependency Pure-$\mathbb{Q}$ & Lean 4.36.0 Certification (`0 Classical.choice`)

1. **Calculus-Free Exact Global Optimality Proof of $R_3 = 185/32$ (`kmeanspp_r3_global_optimality_185_over_32`):**
   Proved via exact algebraic completion of the square over $\mathbb{Z}$ that
   $$\frac{185}{32} - G_1(p) = \frac{185}{32} - \frac{2 + 15p + 5p^2}{(1+p)^2} = \frac{(5p - 11)^2}{32(1+p)^2} \ge 0$$
   for all $p > 0$, attaining equality **iff** $p = p^*_1 = 11/5$.
2. **Exact Hub-Binomial Equivalence & Finite-$N$ Reservoir Recurrence (`hub_binomial_polynomial_identity`, `reservoir_binomial_identity`):**
   Independently verified the exact equivalence between the finite-$N$ hub recurrence, closed form $G_m(1/c) = 1 + H_m + 3(1-\pi_m)/c + 4\pi_m + 4(c-1)\pi_m s_{1,m}$, and difference identity (Lemma 3.4) for $m = 0 \dots 18$, plus universal proof of the binomial absorption identity $(N+h)\binom{N+h-1}{h-1} = h\binom{N+h}{h}$ driving the finite-$N$ reservoir closed form (Theorem 3.3, checked for $N = 2 \dots 7, k = 2 \dots 9$).
3. **Independent Exact Rational Certification of the $k = 18 \leftrightarrow 19$ Phase Transition (`gap_margins_and_a17_exact`, `gap_rank5_to_17_sos_positive`):**
   - Exact `Fraction` evaluation confirming $2 + 2 H_{17} < G_{16}(11/4) < G_{16}(273/100) < J_{18} < 4445581/500000$ ($k = 18$, hub wins) and $J_{19} \le G_{17}(11/4) + \frac{8}{11} G'_{17}(4/11) < 18358381/2042040 = 2 + 2 H_{18}$ ($k = 19$, reservoir wins).
   - Axiom-free Lean certification of $2 + 2 H_{18} = 18358381/2042040$, exact rank 1–4 margins $[0, 21/2, 74/3, 455/12]$, universal SOS positivity $15 D^2 - 12 u D + 4 u^2 = (2u - 3D)^2 + 6 D^2 > 0$, and discriminant endpoints $-4352/27$ and $-197/75$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_kmeanspp_exact_ratio_sharp.py`](src/verify_kmeanspp_exact_ratio_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 83bc5876f4f413d2`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/KMeansPPExactRatioSharp.lean`](lean/KMeansPPExactRatioSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
