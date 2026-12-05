# arXiv:2611.34734 — From NP-Hardness to Exact Tractability Through Sample Abundance

- **Paper**: *From NP-Hardness to Exact Tractability Through Sample Abundance* (2026).
- **Main Result (`Theorem 1`–`Theorem 3`)**: Shows how $O(n / (\log n)^{1/(k-2)})$ additional noisy reference-fiber readings of the same persistent binary sign tensor source make exact maximum-agreement parity optimization ($k \ge 3$) tractable in $O((m+n)\log(n+2))$ word operations, despite worst-case NP-hardness (via MAX-CUT reduction).

## 1. Key Exact Laws & Bounds

1. **Threshold Budget Law (`Theorem 1`)**:
   - With mean degree $d = m/n$, channel bias $\mu = 1 - 2q$, fiber reading bias $\rho = 1 - 2s$, and $L = (\mu^2 d)^{1/(k-2)}$, exact optimization succeeds above the sharp weak-recovery constant:
     $$B_k = \frac{k(k-2)}{(k-1)^{(k-1)/(k-2)}}, \qquad B_3 = \frac{3}{4}.$$
   - At equal allocation, fixed-point update $z' = a + z^{k-1}$ loses its stable fixed point exactly at $z_* = (k-1)^{-1/(k-2)}$, where $z_* - z_*^{k-1} = B_k / k$.
   - Asymmetric allocation invariant via Maclaurin's inequality: $\sum_{i=1}^k \prod_{j \ne i} z_j \le k (\bar z)^{k-1}$, preserving $\sum_i z_i \le k z_*$ whenever $\sum_i a_i \le B_k$.

2. **Reweighted Perturbation Margin & Observable Free Domain (`Sec. 3`, `Eq. 6`, `Eq. 8`)**:
   - Flipping subset $S$ shifts agreement score by $F_Y(T^S) - F_Y(T) = -2 J(S)$, where $J(S) = \sum_{e \in H} \eta_e \mathbf{1}_{|e \cap S| \text{ odd}}$; each strict coordinate-ascent flip increases score by at least $2$, bounding ascent flips by $m$.
   - Under any perturbation $\xi \in \mathcal{U}_\Gamma(H)$ ($\max_v \sum_{e \ni v} |\xi_e| \le \Gamma$), isolating coordinates with observable field $\sum_{e \ni v} Y_e T_e(y) \le 4(J-2) + \lfloor \Gamma \rfloor$ creates components of size $< J$ containing every $\xi$-perturbed optimizer.
   - Positive certificate inequality: $F_\xi(y) - F_\xi(x) \ge F_Y(y) - F_Y(x) - 2 \Gamma d(x,y)$.

3. **Three-Way Clauses (`Theorem 3`) & Inclusion-Minimal Verification Radius (`Eq. 7`, `Theorem 4`)**:
   - Over 3-sign clauses, four even-block orientations satisfy $\alpha_3 = c(\sqrt{a_3}-\sqrt{b_3})^2 = \alpha/4$, forcing any single common cube to keep all $3n$ coordinates free (`d_fix = 3n`) even though comparing the 4 separate orientation domains solves the problem.
   - For any inclusion-minimal strictly improving flip set $S$, every $v \in S$ obeys the degree-coupled witness condition $\sum_{u \in S \setminus \{v\}} w_{uv} \ge \max\{0, \lfloor d_v(x)/2 \rfloor + 1\}$.
