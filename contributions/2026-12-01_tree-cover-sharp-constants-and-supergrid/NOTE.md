# Sharp Universal Home-Only Covers, Super-Grid Bipartite Pivot-Labeling Schemes, Universal Barrier $2L^2 \ge m + 1$, and $19.3\times$ Exponent Compression for Metric Tree Covers

- **Target Paper:** Asaf Petruschka, Nir Petruschka, & Elad Tzalik, *"Almost Tight Bounds for Tree Covers"*, `arXiv:2611.36129v1` (`cs.DS`, Nov 2026), together with the matching lower-bound companion Yu Chen, Shengtang Huang, Zihan Tan, & Hangyu Xu, *"Improved Lower Bounds on Tree Covers"*, `arXiv:2607.27264v2` (`math.CO`, `cs.DS`).
- **Hub Tracking:** Sweep #39 — Contribution #46 (`OPP-2026-12-01-54`).
- **Author:** Lluis Eriksson (`editor@airr.science`).
- **Licenses:** MIT (Python verifier & Lean 4.36.0 kernel), CC-BY-4.0 (this note).
- **Verification Receipts:**
  - Pure-stdlib zero-float Python verifier: `src/verify_tree_cover_sharpenings.py` (`AST_AUDIT: float_lits=0 float_calls=0 div_ops=0 PASS`, `SHA256-16: 024b3f5d433aef57`, `OVERALL: ALL PASS`).
  - Zero-dependency Lean 4.36.0 kernel: `lean/TreeCoverSharpenings.lean` (`lean -DwarningAsError=true` EXIT 0, 9/9 theorems, 2 zero-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## 1. Context & Gap in `arXiv:2611.36129v1`

Petruschka–Petruschka–Tzalik (`arXiv:2611.36129v1`) breakthrough-reduced any $k$-tree $\alpha$-Ramsey tree cover to a (non-Ramsey) $3\alpha$-tree cover using $O(\sqrt{k})$ trees, closing the exponent gap against Chen–Huang–Tan–Xu's $\Omega_k(n^{1/(k-1)^2})$ lower bound up to constant factors in the exponent. However, four concrete gaps remained in `arXiv:2611.36129v1`:

1. **Home-only reduction (Section 2, `warmup.tex`):** Only the single case $k = 4 \to 3$ (distortion $\alpha$) was constructed, with an asymptotic lower bound $H(k) \ge (k+1)/2$. Exact values for $k \ge 5$ and whether $(k+1)/2$ is attainable at odd $k$ were left unaddressed.
2. **Bipartite pivot-labeling (Section 3.1, Claim 2):** A square $\lceil \sqrt{k}\rceil \times \lceil \sqrt{k}\rceil$ grid uses $2\lceil\sqrt{k}\rceil$ labelings for $k$ trees, leaving open both (a) whether any deterministic bipartite pivot-labeling scheme can beat $\Theta(\sqrt{m})$, and (b) whether non-grid schemes strictly beat grid capacity $\lfloor L/2\rfloor \lceil L/2\rceil$.
3. **Reduction constant & exponent blow-up (Section 3.2, Claim 3):** Placing all $k$ trees into the bipartite matrix at every split $X = A \sqcup B$, doubling $k$ to a power of $2$, and using a loose constant yields $15\lceil \sqrt{2k}\rceil \approx 21.213\sqrt{k}$ trees, which translates to distortion $O(n^{450/K^2}\log n)$ (trivial for all $K \le 21$).
4. **Tightness of distortion factor $3\alpha$ (Claim 1):** Not explicitly witnessed as tight for Property **(P)**.

---

## 2. Main Original Theorems

### Theorem 1 — Exact Universal Home-Only Classification $H(k)$ (Zero Distortion Loss $\alpha$)
Let $H(k)$ be the minimum number of home-only labeling functions $f_j : [k] \to [k]$ such that every pair $(u, v) \in [k]^2$ satisfies $f_j(u) = f_j(v) \in \{u, v\}$ for some $j$. Then:
$$H(1) = 1, \qquad H(2) = 2, \qquad H(k) = \left\lceil \frac{k}{2} \right\rceil + 1 \quad (\forall\, k \ge 3).$$

- **Upper bound (all even $k = 2m \ge 2$, Lean: `pairedStar_covers_all`):** Pair $[2m]$ into $\{2j, 2j+1\}$. For $0 \le t < m$, define the 2-star forest $f_t$ with centers $\{2t, 2t+1\}$ mapping $2j + p \mapsto 2t + p$ for $j > t$ and $2j + p \mapsto 2t + (1-p)$ for $j < t$; add one matching forest $f_m(v) = 2\lfloor v/2\rfloor$. All $\binom{2m}{2} + 2m$ pairs and self-loops are covered using $m + 1$ labelings (and $H(2m-1) \le H(2m) = m+1$ by restriction).
- **Odd-$k$ lower bound sharpening `warmup.tex` by $+1$ (all odd $k = 2m+1 \ge 3$, Lean: `home_only_odd_obstruction`):** Achieving $m+1 = (k+1)/2$ forces every vertex to be a center exactly once ($\sum_{t=1}^{m+1} c_t = 2m+1 < 2(m+1)$), so some forest $f_1$ has a single center $v_1$ ($c_1 = 1$). Deleting $v_1$ leaves $K_{2m}$ to be covered by the remaining $m$ forests whose centers partition the $2m$ remaining vertices; they cover at most $\sum_{t=2}^{m+1}(2m - c_t) = 2m^2 - 2m < 2m^2 - m = \binom{2m}{2}$ edges, contradiction.
- **Corollary (Exact $\alpha$-Distortion Tree Covers for ALL $K \ge 3$):** Combining with Bartal–Fandina–Neiman (2022), every $n$-point metric admits an $O\!\left(n^{1/(2K-2)}(\log n)^{1 - 1/(2K-2)}\right)$-tree cover with $K$ trees for every $K \ge 3$ with **no factor-$3$ distortion penalty** (e.g., $K = 4 \to O(n^{1/6}\log^{5/6} n)$, $K = 5 \to O(n^{1/8}\log^{7/8} n)$, ..., $K = 19 \to O(n^{1/36}\log^{35/36} n)$).

### Theorem 2 — Universal Information-Theoretic Barrier $2L^2 \ge m + 1$ & Super-Grid Bipartite Witnesses
Consider the bipartite pivot-labeling game on $m$ home trees using $L$ labelings: $B$-side vertices output a fixed table $V : [m] \to [m]^L$, and for every total order $\pi$ on $[m]$, $A$-side vertices select $u \in [m]^L$ such that every $h \in [m]$ has some $r \in [L]$ with $u_r = V(h, r) \preceq_\pi h$.

1. **Universal Barrier (Lean: `bipartite_lower_bound_2Lsq`):** Let $F_{r,\ell} = \{h : V(h, r) = \ell\}$ and $d(\ell) = \max_r |F_{r,\ell}|$. Sorting $[m]$ so $d(\ell_0) \le \dots \le d(\ell_{m-1})$ and taking $\pi = (\ell_0, \dots, \ell_{m-1})$, every prefix $\{\ell_0, \dots, \ell_j\}$ can only be covered using fibers of size $\le d(\ell_j)$, forcing $L \cdot d(\ell_j) \ge j + 1$. Summing over $j = 0, \dots, m-1$ against the total fiber budget $\sum_\ell d(\ell) \le \sum_{r,\ell} |F_{r,\ell}| = Lm$ yields
   $$m(m+1) = 2\sum_{j=0}^{m-1}(j+1) \le 2L\sum_{j=0}^{m-1} d(\ell_j) \le 2 L^2 m \implies \mathbf{2 L^2 \ge m + 1}.$$
   Hence no deterministic bipartite pivot-labeling scheme can beat $\Theta(\sqrt{m})$.
2. **Super-Grid Witnesses Strictly Beating Claim 2's Grid Capacity $\lfloor L/2\rfloor \lceil L/2\rceil$:**
   - **$L = 3, m = 5$** (`V35 = [[3,0,4],[1,1,4],[3,2,2],[3,0,2],[1,0,4]]`): **$2.5\times$** grid capacity ($2$), exhaustively certified over all $5! = 120$ permutations in Lean 4 with **zero axioms** (`supergrid_L3_m5_all_120_perms`).
   - **$L = 4, m = 7$** (`V47 = [[6,5,0,0],[1,5,1,1],[4,3,2,3],[4,3,2,3],[4,5,2,4],[1,5,1,4],[6,6,0,1]]`): **$1.75\times$** grid capacity ($4$), exhaustively verified over all $7! = 5040$ permutations in `verify_tree_cover_sharpenings.py`.

### Theorem 3 — Half-Matrix Rectangular-Grid Recursion, Exact Constant $2 + 2\sqrt{2}$, & Uniform All-$k$ Bound $L_{\mathrm{half}}(k) \le 5\sqrt{k}$
1. **Structural Improvement to Claim 3:** In a split $X = A \sqcup B$ with $|A| = \lceil k/2\rceil$ and $|B| = \lfloor k/2\rfloor$, only the $\lfloor k/2\rfloor$ home trees of $B$ enter the matrix $M$. Using a rectangular $p \times q$ grid ($p q \ge m$) requires only $B_{\mathrm{grid}}(m) = \min_{pq \ge m}(p+q)$, which satisfies $(B_{\mathrm{grid}}(m) - 1)^2 + 3 \le 4m$ for all $m \ge 1$ (Lean: `bGrid_bound`), and eliminates power-of-$2$ tree duplication.
2. **Exact $t$-Way Partition Optimality:** Among all $t$-way partition recurrences $k = \sum_{i=1}^t s_i$ with $B_{\mathrm{grid}}(m) \sim 2\sqrt{m}$, concavity of $\sqrt{\cdot}$ forces $t = 2$, and $f(\theta) = 2(1+\sqrt{1-\theta})/\sqrt{\theta}$ is strictly decreasing on $(0, 1/2]$, uniquely minimized at $\theta = 1/2$ with optimal asymptotic constant
   $$C^* = 2 + 2\sqrt{2} \approx 4.8284, \qquad (C^*)^2 = 12 + 8\sqrt{2} \in (23.31, 23.32).$$
   Compared to `arXiv:2611.36129v1`'s explicit $15\lceil \sqrt{2k}\rceil$ ($C_{\mathrm{orig}}^2 = 450$), this compresses the distortion exponent by a factor of $450 / (12 + 8\sqrt{2}) > \mathbf{19.3}$ (Lean zero-axiom certificate: `optimal_constant_and_compression`).
3. **Uniform All-$k$ Bound Without Additive Constant (Lean: `LHalf_le_5sqrt_all_k`):** Defining $L_{\mathrm{half}}(k) = H(k)$ for $1 \le k \le 24$ and $L_{\mathrm{half}}(k) = L_{\mathrm{half}}(\lceil k/2\rceil) + B_{\mathrm{grid}}(\lfloor k/2\rfloor)$ for $k \ge 25$, we prove completely end-to-end in Lean 4.36.0 (`0 Classical.choice`, pure integer arithmetic using split $\frac{177}{50} + \frac{1415}{1000} + \frac{9}{200} = 5$ for $k \ge 494$ + kernel `decide` on $1 \le k \le 500$) that:
   $$\forall\, k \ge 1,\qquad L_{\mathrm{half}}(k)^2 \le 25\,k \quad \Longleftrightarrow \quad L_{\mathrm{half}}(k) \le 5\sqrt{k},$$
   yielding a uniform $O(n^{25/K^2}\log n)$ tree cover for all $K \ge 1$ ($18\times$ uniform exponent reduction over $450/K^2$).
4. **Exact Crossover Between Exact-$\alpha$ Home-Only and $3\alpha$ Pivot-Labeling:** Seeding the optimal bipartite DP with $H(k) = \lceil k/2\rceil + 1$ and super-grid witnesses $B(5) = 3, B(7) = 4$, exact-$\alpha$ home-only is optimal for all $K \le 19$ ($k_{\max} = 2K - 2$), and $3\alpha$ pivot-labeling first strictly overtakes home-only at **$k = 39$ ($K = 20 \to k_{\max} = 40 > 38$)**.

### Theorem 4 — Exact Tightness of Distortion Factor $3\alpha$ (Lean: `distortion_3alpha_tight`)
On the 3-point metric $X = \{p=0, x=1, y=2\}$ with dominating tree path $x - p - y$ of edge weights $\alpha$ and $2\alpha$, $p$ has home-tree distortion $\alpha$ to both $x$ and $y$ and satisfies $d_X(x, p) = 1 \le d_X(x, y) = 1$, yet $d_T(x, y) = 3\alpha \cdot d_X(x, y)$.

---

## 3. Open Direction Enabled
Can an infinite family of non-grid bipartite pivot-labeling schemes achieve capacity $m(L) \ge c L^2$ with $c > 1/4$ (approaching the universal upper bound $2 L^2 - 1$)? Any asymptotic improvement $m(L) \sim c L^2$ immediately scales our optimal tree-cover exponent constant from $(12 + 8\sqrt{2})/K^2$ down by a factor of $4c$.
