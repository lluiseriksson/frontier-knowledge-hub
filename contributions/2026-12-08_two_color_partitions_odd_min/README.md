# Combinatorial Properties of Two-Color Partitions with Odd Smallest Part (`arXiv:2612.10649`)

- **Paper:** *Combinatorial Properties of Two-Color Partitions Whose Smallest Part Is Odd* — Yong-Chao Shen (`math.CO`, `math.NT`).
- **Core results verified:**
  1. **Signed weighted positivity (`Theorems 1.2–1.5, 1.8`):** On the Andrews–El Bachraoui two-color partition family $\mathcal C(k,m,n)$ (smallest part $s$ odd occurring $\ge m$ times in blue, blue even parts $\ge s+2k-1$, distinct even parts per color), exact partition enumeration confirms $C'(k,1,n) > 0$, $C'(2,3,n) > 0$ for $n \ge 3$ ($=0$ at $n=1,2$), $C'(2,2,n) > 0$ for $n \ge 2$ ($=0$ at $n=1$), $A(k,1,n) \ge n$, and $B(k,m,n) \ge n - m + 1$ ($n \ge m$).
  2. **Refined $q^2$-multinomial identity (`Theorem 2.2`):** Exact signed series match $\sum_{\pi \in \mathcal C_{a,b,c}(k)} (-1)^{e_g(\pi)} q^{|\pi|} = q^{1+a+b+2kc+c(c-1)} \genfrac{[}{]}{0pt}{}{a+b+c}{a,b,c}_{q^2}$ with nonnegative coefficients across all $a,b,c,k$.
- **Artifacts:**
  - Exact integer $q$-series & partition enumerator verifier: [verify_two_color_partitions_odd_min.py](./verify_two_color_partitions_odd_min.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [TwoColorPartitionsOddMin.lean](./lean/TwoColorPartitionsOddMin.lean)
