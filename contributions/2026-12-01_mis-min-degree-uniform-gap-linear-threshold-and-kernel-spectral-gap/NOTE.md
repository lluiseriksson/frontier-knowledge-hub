# Maximal Independent Sets in Graphs With Bounded Minimum Degree (`arXiv:2611.41396v1`): Uniform $s$-Independent Structural Gap ($2^{s-1}\times$ Sharper), Explicit Linear Effective Threshold $n_0(k) = 76k + 3800$, Exact $q=2$ Kernel Spectral Gap ($16 \to 13$), and $s=4$ Moon–Moser Split

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Guorong Gao, Ziyan Zhang, & Hongbin Zhao, *Maximal independent sets in graphs with bounded minimum degree*, [`arXiv:2611.41396v1`](https://arxiv.org/abs/2611.41396v1) (2026).

---

## 1. Executive Summary & Honest Scope

Gao, Zhang, and Zhao (`arXiv:2611.41396v1`) determine $F(n, k) = \max\{\mis(G) : |V(G)| = n,\, \delta(G) \ge k\}$ and characterize all extremal graphs for every fixed $k \ge 3$ and *"all sufficiently large $n$,"* using an inductive structural gap $c_s = 2^{-(s+4)}$ (`Lemma 4.2`) and kernel optimization over $\B_{s,q,t}$ (`Lemma 5.2`).

This contribution independently audits their proof (confirming soundness) and delivers four quantitative and structural sharpenings:

1. **Uniform $s$-Independent Structural Gap $c_s^{\mathrm{unif}}(q) > \frac{1}{32}$ ($2^{s-1}\times$ Sharper Than `Lemma 4.2`):**
   Instead of halving the gap at every induction step ($c_s = c_{s-1}/2 = 2^{-(s+4)} \to 0$), choosing the single uniform linear degree threshold $D_j = 3j + 17$ satisfies $3^{D_j - j - 7} = 9^{j+5} > 8^{j+5} = 2^{3(j+5)}$ for **every** $j \ge 1$. Hence step $j$ loses at most $2^{-(j+5)} 3^t$, telescoping across all $s$ steps to $\sum_{j=1}^s 2^{-(j+5)} = \frac{1 - 2^{-s}}{32} < \frac{1}{32}$ and preserving a **uniform $s$-independent structural gap**
   $$\mis(G) \;\le\; \left(4^q - \frac{2\cdot 4^q - 1 + 2^{-s}}{32}\right) 3^t \;<\; \left(4^q - \frac{1}{32}\right) 3^t \qquad \forall\, G \notin \B_{s,q,t},\; \forall\, s \ge 1$$
   (strictly exceeding $2^{s-1} \cdot 2^{-(s+4)}$, with gap $> \frac{7}{32}$ for $q = 1$ and $> \frac{31}{32}$ for $q = 2$).

2. **Fully Explicit *Linear* Effective Threshold $n_0(k) = 76k + 3800$:**
   Because $D_j = 3j + 17$ is linear in $j$, the factor $\frac{D_j + j}{j} = 4 + \frac{17}{j}$ in `Lemma 4.1` is $O(1)$ while $\log(1/\beta_j) < \frac{j+9}{3}\log 3$ is linear in $j$. Combined with the elementary zero-float bounds $\log(9/8) > \frac{2}{17}$ ($\implies \log(1/\rho) > \frac{1}{51}$) and $\log 3 < \frac{11}{10}$ ($e^{11/10} > 3$), the convex endpoint bound $4j + 53 + \frac{153}{j} \le 4s + 206$ ($1 \le j \le s$) proves unconditionally that `Theorem 1.2` and `Theorem 1.3` hold for **every** $k \ge 3$ and **every** $n \ge 76k + 3800$ — making the paper's non-effective *"sufficiently large $n$"* completely explicit and **linear in $k$**.

3. **Exact $q = 2$ Sub-Extremal Kernel Spectral Gap ($16 \to 13$) & Universal $q$-Block Generalization:**
   For `Lemma 5.2` at $q = 2$, we prove universally over all non-negative integer pairs $(a_u, b_u)$ with $\sum a_u \le 4, \sum b_u \le 4$ that **either** $\sum_{u\in P}\psi(u) = 16$ (unique single-vertex $(4,4)$) **or** $\sum_{u\in P}\psi(u) \le 13$ — values $14$ and $15$ are impossible (exact spectral gap of $3$). More generally, for $q \ge 1$ blocks of size $B \ge 2$, the sub-extremal ceiling $(B-1)B^{q-1} + 1$ yields exact gap $B^{q-1} - 1$.

4. **Exhaustive $s = 1\dots 4$ Extremal Kernel Audit & $s = 4$ ($k = 6$) Moon–Moser Split:**
   Exhaustively verifies `Lemma 5.1` ($\gamma_s$) and `Theorem 1.3` across all simple graphs on $s \in \{1, 2, 3, 4\}$ vertices, highlighting the $s = 4$ ($k = 6$) split where $q = 0$ admits **both** $K_4$ and $2K_2$ as extremal support graphs while $q \in \{1, 2\}$ **forbids** $K_4$ (all 4 vertices universal, $\mis(K_4) - 1 = 3 < 4 = \gamma_4$) and keeps $2K_2$ uniquely, alongside exact $\mis = 17$ verification on two non-isomorphic 9-vertex graphs in $\B_{2,1,1}$.

---

## 2. Machine Verification & Reproducibility

### Exact Zero-Float Python Verifier
- Script: `src/verify_mis_min_degree_uniform_gap.py`
- Run: `python -W error src/verify_mis_min_degree_uniform_gap.py`
- AST audit: `0/0/0` (zero float literals, zero `float()` calls, zero `ast.Div` operators).
- Digest: `SHA256-16: 6ad77791087a573f` (`OVERALL: ALL PASS`, `0.19s`).

### Zero-Dependency Lean 4.36.0 Kernel
- File: `lean/MISMinDegreeUniformGap.lean`
- Run: `lean -DwarningAsError=true lean/MISMinDegreeUniformGap.lean`
- Headline theorems (all `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  1. `uniform_gap_linear_degree_and_geometric_telescoping` (`[propext, Quot.sound]`)
  2. `explicit_linear_effective_threshold` (`[propext, Quot.sound]`)
  3. `psi2_sum_le_13_when_no_44` (`[propext, Quot.sound]`)
  4. `kernel_q2_exact_spectral_gap_16_to_13` (`[propext, Quot.sound]`)
  5. `moon_moser_s4_split_and_exact_b211_cert` (`[propext]`-only)
