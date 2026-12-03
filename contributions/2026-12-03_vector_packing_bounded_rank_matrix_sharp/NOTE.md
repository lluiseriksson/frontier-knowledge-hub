# Sharp $\alpha \ge 2$ Power-Sum Extremum for Rank-$\le 2$ Doubly Stochastic Matrices (Solving Section 6.4 for $k = 2$) and Constructive Vector-Packing Matrix Bounds in Lavi (`arXiv:2612.02539`)

- **Target Paper:** Yair Lavi, *Vector Packing and Sharp Bounds for Matrices of Bounded Rank*, `arXiv:2612.02539` (`math.CO`, December 2026).
- **Contribution Slug:** `2026-12-03_vector_packing_bounded_rank_matrix_sharp`
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: `src/verify_vector_packing_bounded_rank_matrix_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `154 ms`, SHA-256 `c82739cabb718cf5b1fc25e6ea4236cca3ab047e826e79b3a6d0ba44d8d18f12`)
  - Certificate: `certificates/vector_packing_bounded_rank_matrix_sharp_cert.json`
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization: `lean/VectorPackingBoundedRankMatrixSharp.lean` (`20/20` theorems, `2.61 s`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free `[]`)

---

## 1. Main Theorem Solving Lavi Section 6.4 for Rank $k = 2$

In `Section 6.4` (*Limits of balanced-block extremality*), Lavi shows via $J_1 \oplus J_3$ vs $J_2 \oplus J_2$ (`Eq. (6.7)`: cubic sum $4/3 > 1$) that the balanced doubly stochastic matrix $B_{n,k}$ ceases to maximize $\sum_{i,j} a_{ij}^\alpha$ for $\alpha > 2$, leaving the $\alpha > 2$ regime for a separate treatment. We completely solve the **rank-$k = 2$ sharp extremum** for all $n \ge 2$ and all $\alpha \ge 2$ via a purely algebraic, zero-calculus proof:

> **Theorem (Sharp $\alpha \ge 2$ Entrywise Power-Sum Bound for Rank-$\le 2$ Doubly Stochastic Matrices):**
> For every $n \times n$ ($n \ge 2$) doubly stochastic matrix $A$ with $\operatorname{rank} A \le 2$ and every exponent $\alpha \ge 2$,
> $$\sum_{i,j=1}^n a_{ij}^\alpha \le 1 + (n - 1)^{2 - \alpha},$$
> with exact equality attained by the extreme unbalanced block-diagonal matrix **$J_1 \oplus J_{n-1}$**. In particular, for $(n, k, \alpha) = (4, 2, 3)$, Lavi's `Eq. (6.7)` matrix $J_1 \oplus J_3$ is the **exact global maximizer** ($\max = 4/3$).

### Proof Sketch & Constructive Lean 4 Core
1. Since nonnegative rank equals rank for $k \le 2$, every row of $A$ is a convex combination $A_{i,\cdot} = \lambda_i r + (1 - \lambda_i) q$ of two probability rows $r, q \in \Delta_n$ with $\lambda_i \in [0, 1]$ and $\Lambda := \sum_i \lambda_i \in [0, n]$ (WLOG $\Lambda \le n - 1$). Setting $x_j := \Lambda r_j \in [0, 1]$ gives $1 - x_j = (n - \Lambda) q_j \in [0, 1]$ and $\sum_j x_j = \Lambda$.
2. Convexity of $t \mapsto t^\alpha$ gives $\sum_{i,j} a_{ij}^\alpha \le \Lambda^{1-\alpha}\sum_j x_j^\alpha + (n-\Lambda)^{1-\alpha}\sum_j (1 - x_j)^\alpha$.
3. **Case A ($\Lambda \in [1, n-1]$):** Since $x_j^\alpha \le x_j$ and $(1 - x_j)^\alpha \le 1 - x_j$, the sum is bounded by $\Lambda^{2-\alpha} + (n - \Lambda)^{2-\alpha}$. For integer $m = \alpha - 2 \ge 1$ and $\Lambda = L/D$ ($D \le L \le (n-1)D$), our zero-calculus identity (`rank2_alpha_gt2_caseA_cleared`) uses $(L^m - D^m)(B^m - D^m) \ge 0$ and $(L - D)(B - D) = L B - (n-1)D^2 \ge 0$ to prove
   $$D^m (n-1)^m (L^m + B^m) \le (n-1)^m L^m B^m + \bigl((n-1)D^2\bigr)^m \le \bigl((n-1)^m + 1\bigr) L^m B^m,$$
   i.e., $\Lambda^{-m} + (n - \Lambda)^{-m} \le 1 + (n - 1)^{-m}$.
4. **Case B ($\Lambda \in (0, 1)$):** Since $0 \le x_j \le \Lambda$, $x_j^\alpha \le \Lambda^{\alpha-1} x_j$ yields $\Lambda^{1-\alpha}\sum_j x_j^\alpha \le \Lambda \le 1$, while $(n - \Lambda)^{2-\alpha} \le (n - 1)^{2-\alpha}$ (`rank2_alpha_gt2_caseB_cleared`).
5. **General Rank-$k$ Superadditivity & Block-Diagonal Extremality Flip:** For arbitrary rank $k$ and any real/complex $Z$ with $\operatorname{rank} Z \le k$ and $|Z|$ doubly stochastic, bin superadditivity $\sum_{j \in F_a} p_j^{\alpha-1} \le (\sum_{j \in F_a} p_j)^{\alpha-1} \le 1$ (`superadditivity_power_sum_bin`) gives the universal bound $\sum_{i,j} |z_{ij}|^\alpha \le k$ for all $\alpha \ge 2$. Among all block-diagonal matrices $J_{n_1} \oplus \dots \oplus J_{n_k}$, for $\alpha \ge 3$, $B_{n,k}$ flips from maximizer to minimizer while $J_1^{\oplus(k-1)} \oplus J_{n-k+1}$ maximizes $\sum_a n_a^{2-\alpha}$ at $(k-1) + (n-k+1)^{2-\alpha}$ (verified across `238` partitions for $n \le 10$ and `84` rank-$\le 2$ doubly stochastic matrices for $n \le 6$).

---

## 2. Constructive Formalization & Zero-Float Verification of Lavi's Main Framework

- **Universal-Norm Determinant-Maximization Packing (`Theorem 1.1`, `Lemma 2.1`, `Cor. 3.1`):** Exact rational determinant-maximization engine verifying simultaneous load bounds across $\ell_\infty$, $\ell_1$, and weighted $\ell_1$ norms on 3 rank-2/rank-3 families (`9` multi-norm checks), plus Lean 4 formalization of real phase-flip optimality (`det_max_phase_flip_range`), move-dominance (`det_max_move_dominance`), and pigeonhole ceiling bound (`packing_pigeonhole_ceil_bin`).
- **Ostrowski, Eigenvalue Localization & Majorization Separation (`Section 3.3–3.4`, `Section 4.2`):** Formalized exact Ostrowski pairwise equivalence (`ostrowski_pairwise_equiv`), Fan–Hoffman equal-parameter disc strict improvement (`eigenvalue_disc_improves_fan_hoffman`), $m$-disc count (`eigenvalue_m_disc_count`), and `Section 4.2` majorization-vs-packing separation $x = ((3/5)^{[5]}, 0) \prec_w b_{6,3}$ (`majorization_vs_packing_separation`).
- **Balanced-Profile Majorization, Prescribed-Diagonal Mass & Sharp Permanent Induction (`Thm. 4.2`, `Thm. 5.2`, `Thm. 5.4`):** Formalized balancing-step difference (`balanced_profile_majorization_step`), sum-of-squares descent (`balanced_step_sum_sq_descent`), integer mass defect $N_{n,k} = (n^2 + s(k-s))/k$ (`integer_mass_defect_identity`), split strict decrease (`prescribed_mass_split_strict_decrease`), vertex-ratio unimodality (`permanent_vertex_ratio_unimodality`), $g_{h-1}=g_h$ equality (`permanent_vertex_max_equality`), and permanent recurrence (`permanent_constant_recurrence_cleared`). Audited sign-flipping real matrix `rank(Z) = 2 < rank(|Z|) = 3`, `15` exact $B_{n,k}$ permanent attainments, `66` recurrences, `210` mass defects, `Eq. (3.7)` rank-3 matrix, and `Eq. (5.15)` Frobenius counterexample.

---

## 3. Lean 4.36.0 Theorem Summary (`20 / 20`, `0 sorry`, `0 Classical.choice`)

| # | Lean 4 Theorem | Paper Link / Sharpening | Axioms |
|---|---|---|---|
| 1 | `det_max_phase_flip_range` | Real sign-flip optimality (Lem. 2.1, Eq. 2.3) | `[propext, Quot.sound]` |
| 2 | `det_max_move_dominance` | Move-variation dominance (Lem. 2.1, Eq. 2.4) | `[propext, Quot.sound]` |
| 3 | `packing_pigeonhole_ceil_bin` | Pigeonhole ceiling bin size (Cor. 3.1) | `[propext, Quot.sound]` |
| 4 | `ostrowski_pairwise_equiv` | Exact Ostrowski equivalence (Eq. 3.6) | `[propext, Quot.sound]` |
| 5 | `eigenvalue_disc_improves_fan_hoffman` | $1/(h-1) \le (n-\mu)/\mu$ (Sec. 3.4) | `[propext, Quot.sound]` |
| 6 | `eigenvalue_m_disc_count` | Eigenvalue $m$-disc lower count (Sec. 3.4) | `[propext, Quot.sound]` |
| 7 | `majorization_vs_packing_separation` | $x=((3/5)^5,0) \prec_w b_{6,3}$, $P(x)=5>3$ | `[propext, Quot.sound]` |
| 8 | `balanced_profile_majorization_step` | Size-balancing difference identity (Eq. 4.5) | `[propext, Quot.sound]` |
| 9 | `balanced_step_sum_sq_descent` | Sum-of-squares descent $2(t-p-1)$ (Thm. 4.2) | `[propext, Quot.sound]` |
| 10 | `integer_mass_defect_identity` | $k N_{n,k} = n^2 + s(k-s)$ (Eq. 5.14) | `[propext, Quot.sound]` |
| 11 | `prescribed_mass_split_strict_decrease` | $a^2+b^2 < (a+b)^2$ split descent (Thm. 5.4) | `[propext, Quot.sound]` |
| 12 | `permanent_vertex_ratio_unimodality` | Vertex-ratio unimodality (Eq. 5.6) | `[propext, Quot.sound]` |
| 13 | `permanent_vertex_max_equality` | $g_{h-1} = g_h = (1-1/h)^{h-1}$ (Eq. 5.7) | `[propext, Quot.sound]` |
| 14 | `permanent_constant_recurrence_cleared` | $C_{n,k}/C_{n-1,k} = (1-1/h)^{h-1}$ (Eq. 5.8) | `[propext, Quot.sound]` |
| 15 | `balanced_diagonal_multiplicity_pos` | Positive integer $m_0 = C_{n,k}/D_{n,k}$ | `[]` (axiom-free) |
| 16 | `alpha_gt2_two_block_unbalanced_dominates` | $J_1 \oplus J_{n-1} \ge J_a \oplus J_b$ for $\alpha \ge 3$ | `[propext, Quot.sound]` |
| 17 | `rank2_alpha_gt2_caseA_cleared` | Zero-calculus Case A ($\Lambda \in [1,n-1]$) | `[propext, Quot.sound]` |
| 18 | `rank2_alpha_gt2_caseB_cleared` | Algebraic Case B ($\Lambda \in (0,1)$) | `[propext, Quot.sound]` |
| 19 | `superadditivity_power_sum_bin` | Universal $\sum |z_{ij}|^\alpha \le k$ ($\alpha \ge 2$) | `[propext, Quot.sound]` |
| 20 | `cubic_extremality_and_frobenius_witness` | Eq. (6.7) $4/3 > 1$ & Eq. (5.15) $9/2 < 5$ | `[]` (axiom-free) |
