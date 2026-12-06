# Optimal Homological Stability for Hurwitz Spaces and Arithmetic Statistics (Ma, `arXiv:2611.23721`)

- **Cycle:** `968`
- **Date:** `2026-12-06`
- **Paper:** *Optimal homological stability: bounding secondary terms of Cohen-Lenstra moments and $S_d$-fields over $\mathbb{F}_q[t]$* (`main.tex`)
- **Author:** Zhao Yu Ma
- **ArXiv:** `2611.23721` (`math.NT`, `math.AG`, `math.AT`)
- **Primary Lemma:** `ma_optimal_homological_stability_hurwitz`
- **Verification:** `OVH Python (verify_ma_optimal_homological_stability_hurwitz.py, -W error) + Lean 4.36.0 (MaOptimalHomologicalStabilityHurwitz.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Staircase Extrapolation Homological Stability Theorem (`Theorem thm: main theorem`):**
   Suppose $H_*(\mathrm{Hur}^c, \mathbb{Q})$ stabilizes wrt a central element $U \in H_0(\mathrm{Hur}^c_a, \mathbb{Q})$ in an $(N, I)$-staircase ($N \ge 1, 0 \le I < N$; i.e., for all $n \le N$, multiplication by $U$ is an isomorphism for $i \le I - N + n$ and surjective for $i = I - N + n + 1$). Then $H_*(\mathrm{Hur}^c, \mathbb{Q})$ is globally homologically stable with slope $s = \frac{I+1}{N+1}$: for all $n \ge N$, $U$ is an isomorphism for
   $$i \le (I + 1)\left\lfloor \frac{n + 1}{N + 1} \right\rfloor + \max\Bigl(I + \bigl\{(n + 1) \bmod (N + 1)\bigr\} - N,\, 0\Bigr) - 1,$$
   and surjective one degree higher. As verified on $c^{\mathrm{trn}}_{S_3}$ with $(N, I) = (4, 0)$, the resulting slope $1/5$ predicts $H_1$-stabilization precisely at $n = 9$ (tight).
2. **Secondary-Term Bounds over $\mathbb{F}_q[t]$ (Section 1):**
   Extrapolating finite-range homology and $H_0$ yields improved exponents on full secondary-plus-error terms for $S_d$ degree-$d$ function fields with squarefree discriminant ($\le 0.886$ for $S_5$, $\le 0.917$ for $S_6$, $\le 0.947$ for $S_7$) and odd-$k$ Cohen–Lenstra moments ($\le -1/10 + \epsilon$, and $\le -1/4 + \epsilon$ for $k = 7$).
