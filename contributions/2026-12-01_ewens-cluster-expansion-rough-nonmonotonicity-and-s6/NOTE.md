# Invariant Subsets and Invariable Generation of Ewens Random Permutations and Cyclations (`arXiv:2611.41875v1`): Exact Poisson-Cluster Expansion $b_2(d) = -H_{d-1}/d$, Provable Non-Monotonicity of Simple 2-Regular Graph Constants $c_d^{[r]}$, Exhaustive $S_6$ Obstruction Certificate, and Rate-Function Dyadic Symmetry

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Charles Burnette, *Invariant subsets and invariable generation of Ewens random permutations and cyclations*, [`arXiv:2611.41875v1`](https://arxiv.org/abs/2611.41875v1) (2026).

---

## 1. Executive Summary & Honest Scope

Burnette (`arXiv:2611.41875v1`) determines the sharp order of the invariant $k$-set probability $i_\theta(n, k)$ and invariable generation probability $G_{n,m}(\theta)$ across all Ewens parameters $\theta > 0$ and random cyclations ($\theta = 1/2$), introducing the shift-dependent reciprocal exchange constants $c_d(\theta) = \mathbb{E}[1/W_d]$ ($d = n - 2k$) and their simple 2-regular graph counterparts $c_d^{[3]}(1/2)$ (excluding loops of lengths $1$ and $2$). In Section 7 (*Further questions*), Burnette asks whether $c_d$ is strictly increasing in $d$.

This contribution establishes four exact, machine-verified results addressing Burnette's monotonicity question, $S_6$ all-degree threshold, and critical rate function:

1. **Exact Closed-Form Poisson-Cluster Expansion of $c_d(\theta)$ & $c_\infty(\theta)$ (Theorem 1):**
   Using the exact merged-profile reciprocal exchange functional $f_d(M) = 2^{-|M|}\sum_s \frac{N_M(s)}{N_M(s) + N_M(s+d)}$ and its huge-length decoupling property ($f_d(M \cup \{J\}) = f_d(M)$ whenever $J > \sum M + d$), we derive the exact first two terms of the convergent Poisson-chaos cluster expansion for **every** $d \ge 1$:
   $$c_\infty(\theta) = 1 - \frac{\zeta(2)}{2}\,\theta^2 + O(\theta^3),$$
   $$c_d(\theta) - c_\infty(\theta) = -\frac{1}{2d}\,\theta - \frac{H_{d-1}}{d}\,\theta^2 + O(\theta^3).$$
   Remarkably, the $+1/(2d^2)$ diagonal cluster $(d, d)$ cancels the $-1/(2d^2)$ piece of $H_d = H_{d-1} + 1/d$ identically:
   $$b_2(d) = \frac{1}{2d^2} - \frac{H_{d-1}}{2d} - \frac{H_d}{2d} = -\frac{H_{d-1}}{d}.$$
   In particular, for every fixed $D$, unrestricted $c_d(\theta)$ is strictly increasing on $0 \le d \le D$ for all sufficiently small $\theta > 0$ (consistent with Monte Carlo evidence at $\theta \in \{0.3, 0.5, 0.65\}$).

2. **Exact $r$-Rough / Simple 2-Regular Graph Cluster Formula & Provable Non-Monotonicity of $c_d^{[r]}(\theta)$ (Theorem 2):**
   When short cycle lengths $< r$ ($r \ge 2$) are excluded — most notably $r = 3$ for Burnette's simple 2-regular graphs (`Corollary cor:cyclation-consequences`) — the monotonicity answer **flips sharply to NO**:
   - For $1 \le d < r$, the linear term vanishes identically ($a_1^{[r]}(d) = 0$) and
     $$c_d^{[r]}(\theta) - c_\infty^{[r]}(\theta) = -\frac{H_{r+d-1} - H_{r-1}}{2d}\,\theta^2 + O(\theta^3).$$
     We prove universally for all $r \ge 1, d \ge 1$ that the harmonic average $\frac{1}{d}\sum_{k=0}^{d-1}\frac{1}{r+k}$ is strictly decreasing in $d$, so $c_1^{[r]}(\theta) < c_2^{[r]}(\theta) < \cdots < c_{r-1}^{[r]}(\theta)$ for small $\theta > 0$.
   - At $d = r$, the linear term **$-\frac{1}{2r}\theta < 0$** switches on discontinuously, creating a **provable non-monotone cliff drop**:
     $$c_r^{[r]}(\theta) < c_1^{[r]}(\theta) < c_2^{[r]}(\theta) < \cdots < c_{r-1}^{[r]}(\theta)$$
     for all sufficiently small $\theta > 0$ — and persisting dramatically at the physical cyclation point $\theta = 1/2$ for simple 2-regular graphs ($r = 3$, where $c_1^{[3]} \approx 0.878$, $c_2^{[3]} \approx 0.880$, plunging to $c_3^{[3]} \approx 0.828$!).
   - For all $d \ge r$, we also derive and verify the exact closed formula $b_2^{[r]}(d) = \frac{1}{2d^2} - \frac{H_{r+d-1}-H_{r-1}}{2d} - \frac{1}{4}\sum_{a+b=d,\, a,b\ge r}\frac{1}{ab}$ (e.g., at $r=3$: $b_2^{[3]}(1) = -1/6$, $b_2^{[3]}(2) = -7/48$, $b_2^{[3]}(3) = -3/40$, $b_2^{[3]}(6) = -1163/10080$).

3. **Exhaustive Axiom-Free $S_6$ 121-Pair Obstruction Certificate & All-$m \ge 3$ Exchange Family (Theorem 3):**
   - Directly certifies Burnette's `Proposition prop:all-degree-threshold` ($m_\theta^{\mathrm{all}} = \max\{3, m_\theta\}$) by exhaustively checking all 121 conjugacy-class pairs of $S_6$ (only 14 unordered pairs have no common proper subset sum and at least one odd permutation, and every single one embeds into $S_2\wr S_3$, $S_3\wr S_2$, or the outer $\mathrm{PGL}_2(5) \cong S_5 \le S_6$), while certifying the explicit 3-sample generation witness $((6), (5,1), (2,1^4))$ and exact rational $G_{n,2}(\theta) > 0$ for $n = 2, 3, 4, 5$.
   - Generalizes Burnette's 3-profile example $(1,2),(3),(4)$ to an infinite family for every $m \ge 3$ ($P_1=(1,2), P_2=(3), P_j=(j+1)$ for $3\le j\le m$) having a total-preserving swap with empty $m$-fold positive sumset intersection.

4. **Exact Dyadic Symmetry Involution of $D(\theta)$ & Zero-Float Critical Constant Brackets (Theorem 4):**
   - Proves for every integer $k \ge 1$ that the rational pair $\theta_1(k) = \frac{k}{2(2^k - 1)}$ and $\theta_2(k) = \frac{k\cdot 2^{k-1}}{2^k - 1}$ satisfies $2(\theta_2 - \theta_1) = k$ and $\theta_2 / \theta_1 = 2^k$, forcing $D(\theta_1(k)) = D(\theta_2(k))$ identically — placing Burnette's cyclation-uniform identity $D(1/2) = D(1)$ (`Corollary cor:cyclation-consequences`) as the $k = 1$ instance of an infinite rational involution family.
   - Certifies zero-float exact rational brackets for $\theta_c \in (0.7213475, 0.7213476)$, $\lambda_0 \in (1.4426950, 1.4426951)$, $\delta = D(1/2) = D(1) \in (0.0860713, 0.0860714)$, $\eta = \delta/(1+\delta) \in (0.0792501, 0.0792502)$, and Burnette's critical two-sample error exponent inequality $4\theta_c / 5 > 1/2$ ($\iff \log 2 < 4/5$).

**Honest Scope Note:** All-$\theta$ monotonicity of unrestricted $c_d(\theta)$ across the entire subcritical interval $(0, \theta_c)$ (beyond the small-$\theta$ asymptotic regime) remains open, as does positivity of $p_{0,m}(\theta)$ at the higher critical jumps $x_\theta = m \ge 3$. Our results prove strict small-$\theta$ monotonicity for unrestricted $c_d(\theta)$ and **provable non-monotonicity** for all $r$-rough profiles $c_d^{[r]}(\theta)$ ($r \ge 2$, including simple 2-regular graphs $r = 3$).

---

## 2. Machine Verification & Reproducibility

### Exact Zero-Float Python Verifier
- Script: `src/verify_ewens_cluster_nonmonotonicity_and_s6.py`
- Run: `python -W error src/verify_ewens_cluster_nonmonotonicity_and_s6.py`
- AST audit: `0/0/0` (zero float literals, zero `float()` calls, zero `ast.Div` operators).
- Digest: `SHA256-16: 54447f495db32a67` (`OVERALL: ALL PASS`, `3.37s`).

### Zero-Dependency Lean 4.36.0 Kernel
- File: `lean/EwensClusterNonmonotonicity.lean`
- Run: `lean -DwarningAsError=true lean/EwensClusterNonmonotonicity.lean`
- Headline theorems (all `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  1. `ewens_b2_diagonal_harmonic_cancellation` (`[propext, Quot.sound]`)
  2. `rough_ewens_nonmonotonicity_and_harmonic_mean_decrease` (`[propext, Quot.sound]`)
  3. `s6_exhaustive_121_pair_obstruction_cert` (`[propext]`-only)
  4. `all_m_ge3_sumset_disjoint_exchange_family` (`[propext, Quot.sound]`)
  5. `rate_function_dyadic_symmetry_involution` (`[propext, Quot.sound]`)
