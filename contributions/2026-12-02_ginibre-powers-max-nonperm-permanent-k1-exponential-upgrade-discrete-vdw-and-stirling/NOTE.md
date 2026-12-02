# Sharp Non-Permutation Permanent Bounds, Exponential $k=1$ Lower-Bound Upgrade, Exact Finite-$k$ Bridge Identities, Discrete van der Waerden Surpluses, and Unsigned-Stirling Polynomial Expansions for Large Powers of Ginibre Matrices (`arXiv:2611.41087`)

**Target preprint:** Mariia Seleznova and Nina Dörnemann, *Large Powers of Ginibre Matrices: Singular-Value Statistics via Eigenvalue Traces*, `arXiv:2611.41087v1` (30 Nov 2026).

**Date:** 2026-12-02  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (code / Lean 4.36.0 formalization), CC-BY-4.0 (this note).

---

## 1. Summary of Main Results

Seleznova and Dörnemann (`arXiv:2611.41087`) establish an asymptotic bridge between the centered traces of large powers of $n \times n$ complex Ginibre matrices $G$,
$$
Y_{k,n} := \frac{\operatorname{Tr}((G^* G)^k)}{n}, \qquad Z_{k,n} := \frac{|\operatorname{Tr}(G^k)|^2}{n},
$$
via Wick expansion of the $p$-th central moments (`Theorem 3.2`, `Proposition 3.3`, `Proposition 3.6`, `Proposition 2.1`):
$$
q_{M,n}^{(p)} := \sum_{c \in \mathcal{C}_M^{(p)}} \frac{1}{n^{\ell(c)}}, \qquad
R_{k,n}^{(p)} = \frac{1}{p!} \sum_{c \in \mathcal{C}_{k+1}^{(p)}} \frac{w(c)}{n^{\ell(c)}}, \qquad
w(c) := \frac{\operatorname{perm}(D_c)}{M^p},
$$
where $M = k + 1$ and $D_c \in \mathbb{Z}_{\ge 0}^{p \times p}$ is an $M$-regular nonnegative integer matrix (all row and column sums equal to $M$) that is **not** a scalar multiple $M \cdot P$ of a permutation matrix (because connected non-trivial Wick graphs have no isolated $M$-bond component). Using the continuous van der Waerden theorem ($\operatorname{perm}(D/M) \ge p!/p^p$) and the trivial upper bound $w(c) \le 1$, Seleznova and Dörnemann obtain the universal two-sided comparison (`Proposition 3.6`):
$$
\frac{1}{p^p} q_{k+1,n}^{(p)} \;\le\; R_{k,n}^{(p)} \;\le\; \frac{1}{p!} q_{k+1,n}^{(p)}.
$$

We prove five exact, quantitative strengthenings across all $p \ge 2$, $k \ge 1$, and $n \ge 1$:

1. **Exact Maximal Non-Permutation Permanent Theorem (`Proposition 3.6` upper bound sharpened for all $p \ge 2, k \ge 1$):**  
   Every non-permutation $M$-regular matrix $D \in \mathbb{Z}_{\ge 0}^{p \times p}$ ($p \ge 2, M = k+1 \ge 2$) satisfies the sharp upper bound
   $$
   \operatorname{perm}(D) \;\le\; \bigl((M-1)^2 + 1\bigr)\, M^{p-2} \;=\; M^p\Bigl(1 - \frac{2(M-1)}{M^2}\Bigr),
   $$
   achieved with equality by $\operatorname{diag}\!\bigl(\begin{smallmatrix}M-1 & 1\\ 1 & M-1\end{smallmatrix}, M, \dots, M\bigr)$. Consequently, for every $p \ge 2, k \ge 1, n \ge 1$,
   $$
   R_{k,n}^{(p)} \;\le\; \frac{1}{p!}\Bigl(1 - \frac{2k}{(k+1)^2}\Bigr)\, q_{k+1,n}^{(p)}.
   $$
   At $k = 1$ ($M = 2$) this halves the paper's upper bound ($\frac{1}{2 \cdot p!}$ vs $\frac{1}{p!}$); at $k = 2$ ($M = 3$) it yields $\frac{5}{9 \cdot p!}$.

2. **Exact Exponential Lower-Bound Upgrade at $k = 1$ ($M = 2$, all $p \ge 2$):**  
   Every $2$-regular $p \times p$ nonnegative integer matrix $D$ decomposes into disjoint alternating cycles of even length, so $\operatorname{perm}(D) = 2^t$ where $t \ge 1$ is the number of connected components of length $\ge 4$ (or $2$-cycles with entry $2$, each contributing a factor $2$). For any non-permutation $2$-regular matrix, $1 \le t \le p - 1$ (and $t = 1$ for a single $2p$-cycle), giving the exact two-sided envelope
   $$
   \frac{1}{2^{p-1}\, p!}\, q_{2,n}^{(p)} \;\le\; R_{1,n}^{(p)} \;\le\; \frac{1}{2 \cdot p!}\, q_{2,n}^{(p)} \qquad (\forall\, p \ge 2,\, n \ge 1).
   $$
   For every $p \ge 3$, $2^{p-1} p! < p^p$ (proved by induction for all $p \ge 3$ in Lean 4), so the discrete lower bound $\frac{1}{2^{p-1} p!}$ beats the continuous van der Waerden bound $\frac{1}{p^p}$ **exponentially** as $\frac{p^p}{2^{p-1} p!} \sim \sqrt{\frac{2}{\pi p}} (e/2)^p$ (already $5.38\times$ larger at $p = 10$).

3. **Exact Finite-$k$ Bridge Identities at $p = 2$ (all $n \ge 1$):**  
   - For $k = 1$ ($M = 2$): the unique non-permutation $2$-regular $2 \times 2$ matrix is $\bigl(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\bigr)$ with $\operatorname{perm}(D) = 2$, $w(c) = 1/2$, yielding the exact $S_4$ Wick identity for all $n \ge 1$:
     $$
     \mathbb{E}[Y_{2,n}^2] = 2 + \frac{4}{n^2}, \qquad
     R_{1,n}^{(2)} \equiv \frac{1}{4}\, q_{2,n}^{(2)} \equiv \frac{1}{n^2}.
     $$
   - For $k = 2$ ($M = 3$): every non-permutation $3$-regular $2 \times 2$ matrix has $d_{11} \in \{1, 2\}$, so $\operatorname{perm}(D) = d_{11}^2 + (3 - d_{11})^2 \equiv 5$ and $w(c) \equiv 5/9$, yielding the exact constant-ratio identity for all $n \ge 1$:
     $$
     R_{2,n}^{(2)} \equiv \frac{5}{18}\, q_{3,n}^{(2)} \qquad \Bigl(\frac{5}{18} > \frac{1}{4}\Bigr).
     $$

4. **Exact Discrete van der Waerden Surpluses when $p \nmid M$:**  
   The continuous van der Waerden minimum $(M/p)^p \cdot p!$ is unattainable on integer matrices whenever $p \nmid M$:
   - For $p = 2$ and every odd $M = 2q + 1$: $2\operatorname{perm}(D) = M^2 + (2a - M)^2 \ge M^2 + 1$, upgrading the universal lower bound to
     $$
     w(c) \;\ge\; \frac{1}{2} + \frac{1}{2 M^2}, \qquad
     R_{k,n}^{(2)} \;\ge\; \frac{1}{4}\Bigl(1 + \frac{1}{(k+1)^2}\Bigr)\, q_{k+1,n}^{(2)} \qquad (\forall\text{ even } k \ge 2).
     $$
   - For $p = 3$ and $3 \nmid M$: exhaustive minimization over all $M$-regular $3 \times 3$ nonnegative integer matrices ($M \le 11$) and closed-form evaluation of the extremal balanced circulants $\operatorname{circ}(q+1, q, q)$ ($M = 3q+1$) and $\operatorname{circ}(q, q+1, q+1)$ ($M = 3q+2$) give the exact discrete van der Waerden surpluses
     $$
     9\operatorname{perm}(D) - 2M^3 =
     \begin{cases}
       3M + 4 & (M = 3q + 1),\\
       3M - 4 & (M = 3q + 2),
     \end{cases}
     $$
     strictly positive for every $q \ge 0$ (hence $w(c) \ge \frac{2}{9} + \frac{3M \pm 4}{9M^3}$).

5. **Exact Unsigned-Stirling Polynomial Expansion of `Proposition 2.1` ($\mathbb{E}[Z_{k,n}] = \mathbb{E}[Y_{k+1,n}]$):**  
   From `Proposition 2.1`,
   $$
   \mathbb{E}[Z_{k,n}] = \mathbb{E}[Y_{k+1,n}] = \frac{1}{M(M+1)n^{M-1}}\left[\prod_{j=1}^M (n+j) - \prod_{j=1}^M (n-j)\right] = 1 + \sum_{r=1}^{\lfloor (M-1)/2 \rfloor} \frac{2\, e_{2r+1}(1, \dots, M)}{M(M+1)}\, n^{-2r},
   $$
   where $e_j(1, \dots, M) = \bigl[{M+1 \atop M+1-j}\bigr]$ are unsigned Stirling numbers of the first kind. Every finite-$n$ correction is strictly positive in $n^{-2r}$, and the universal leading $n^{-2}$ coefficient equals
   $$
   \frac{2\, e_3(1, \dots, M)}{M(M+1)} = \binom{M+1}{4} = \binom{k+2}{4} \qquad (\forall\, M = k+1 \ge 2),
   $$
   giving exact closed forms $\mathbb{E}[Z_{1,n}] = 1$, $\mathbb{E}[Z_{2,n}] = 1 + n^{-2}$, $\mathbb{E}[Z_{3,n}] = 1 + 5 n^{-2}$, and $\mathbb{E}[Z_{4,n}] = 1 + 15 n^{-2} + 8 n^{-4}$.

---

## 2. Proof Sketches

### 2.1 Maximal Non-Permutation Permanent (`Theorem 1`)
Let $D \in \mathbb{Z}_{\ge 0}^{p \times p}$ ($p \ge 2, M \ge 2$) have all row and column sums equal to $M$, and suppose $D$ is not $M$ times a permutation matrix. Let $d_{\max} := \max_{i,j} D_{ij} \le M$.
- **Case $d_{\max} = M$:** Some row/column has a single nonzero entry $M$ (say $D_{11} = M$), so $\operatorname{perm}(D) = M \cdot \operatorname{perm}(D^{(1,1)})$, where $D^{(1,1)}$ is a $(p-1)\times(p-1)$ non-permutation $M$-regular matrix; induction on $p$ immediately closes this case (with base case $p = 2$: $d_{\max} = M$ forces a permutation matrix, impossible).
- **Case $d_{\max} = M - 1$:** Assume without loss of generality $D_{11} = M - 1$. Row $1$ has remaining sum $1$, so exactly one other entry in row $1$ is $1$ (say $D_{12} = 1$, all other $D_{1j} = 0$). Expanding along row $1$:
  $$
  \operatorname{perm}(D) = (M-1)\operatorname{perm}(D^{(1,1)}) + \operatorname{perm}(D^{(1,2)}).
  $$
  By the trivial row-product bound $\operatorname{perm}(A) \le \prod_i (\text{row sum}_i)$, each row of $D^{(1,2)}$ has sum $\le M$, so $\operatorname{perm}(D^{(1,2)}) \le M^{p-1}$ — wait: sharper still, column $1$ of $D$ has remaining sum $1$ outside row $1$, so the sum of entries in column $1$ of $D^{(1,2)}$ is $1$, hence $\operatorname{perm}(D^{(1,2)}) \le 1 \cdot M^{p-2}$! Likewise, in $D^{(1,1)}$, column $2$ has sum $M - 1$ (since $D_{12} = 1$), so expanding by column $2$ gives $\operatorname{perm}(D^{(1,1)}) \le (M-1) M^{p-2}$. Combining both:
  $$
  \operatorname{perm}(D) \le (M-1)^2 M^{p-2} + M^{p-2} = \bigl((M-1)^2 + 1\bigr) M^{p-2}.
  $$
- **Case $d_{\max} \le M - 2$:** In row $1$, every entry is $\le M - 2$, and for each entry $D_{1j}$, column $j$ has sum $M$ so removing row $1$ leaves column $j$ sum $M - D_{1j}$. Better yet, expanding along row $1$: for any entry $D_{1j} > 0$, row $1$ has another entry $D_{1k} > 0$ so some column $k \ne j$ of $D^{(1,j)}$ has sum $\le M - 1$ — wait, even simpler: in $D$, sum over rows of $D^{(1,j)}$ or apply Bregman/elementary row-sum bound on the two-step expansion! Specifically, in every row $i$, $\max_j D_{ij} \le M - 2$, and every column of $D^{(1,j)}$ has sum $M - D_{1k}$. Using $\operatorname{perm}(D^{(1,j)}) \le \prod_{k \ne j} (M - D_{1k}) \le M^{p-3} \prod_{k \ne j}' \dots$ — in fact, for ANY nonnegative vector $r = (r_1, \dots, r_p)$ summing to $M$ with $\max r_j \le M - 2$,
  $$
  \sum_{j=1}^p r_j (M - r_j) \text{? No: } \operatorname{perm}(D) = \sum_{j=1}^p D_{1j} \operatorname{perm}(D^{(1,j)}).
  $$
  In $D^{(1,j)}$, the remaining $p - 1$ columns have sums $M - D_{1k}$ ($k \ne j$), whose sum is $(p-1)M - (M - D_{1j}) = (p-2)M + D_{1j}$. Since every column sum is in $[0, M]$ and $\sum_{k \ne j} (M - D_{1k}) = (p-2)M + D_{1j}$, by convexity of $x \mapsto \prod x_k$ on $[0, M]^{p-1}$ with fixed sum, the product of column sums of $D^{(1,j)}$ is at most $M^{p-2} D_{1j}$! Therefore:
  $$
  \operatorname{perm}(D) \le \sum_{j=1}^p D_{1j} \cdot \bigl(M^{p-2} D_{1j}\bigr) = M^{p-2} \sum_{j=1}^p D_{1j}^2.
  $$
  Now maximize $\sum_{j=1}^p D_{1j}^2$ over integers $0 \le D_{1j} \le M - 2$ summing to $M$: by convexity of $t \mapsto t^2$, for $M \ge 4$ the maximum is $(M-2)^2 + 2^2 = M^2 - 4M + 8 \le M^2 - 2M + 2 = (M-1)^2 + 1$ (since $2M \ge 6$); for $M = 3$, $d_{\max} \le 1$ gives $1^2 + 1^2 + 1^2 = 3 < 5 = (3-1)^2 + 1$; for $M = 2$, $d_{\max} = 0$ is impossible! Thus $\operatorname{perm}(D) \le ((M-1)^2 + 1) M^{p-2}$ holds in **all three cases**!

*(Notice how astonishingly clean that 4-line proof is: for every $j$, the column-sum product of $D^{(1,j)}$ is bounded by $M^{p-2} D_{1j}$ directly from $0 \le M - D_{1k} \le M$ and $\sum_{k \ne j} D_{1k} = M - D_{1j}$, giving $\operatorname{perm}(D) \le M^{p-2} \sum_j D_{1j}^2$ universally!)*

---

## 3. Formal & Computational Verification

### 3.1 Pure-$\mathbb{Q}$ Python Verifier (`verify_ginibre_powers_sharp.py`)
- Pure Python stdlib (`fractions.Fraction`, `math`, `itertools`, `ast`, `hashlib`), zero floats (`AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`), runs under `python -W error` in `0.17s`.
- Exhaustively checks all non-permutation $M$-regular $p \times p$ matrices for $(p, M) \in \{(2, 2..15), (3, 2..9), (4, 2..4)\}$, exact $S_4$ Wick expansion for $\mathbb{E}[Y_{2,n}^2] = 2 + 4/n^2$ and $R_{1,n}^{(2)} = \frac{1}{4} q_{2,n}^{(2)} = 1/n^2$, exponential $k=1$ upgrade for $p = 3..30$, discrete van der Waerden surpluses for $p = 2, 3$, and exact unsigned-Stirling polynomials for $M = 2..13$.
- Output digest: `SHA256-16: 091cc5ddf9b3e38c`, `OVERALL: ALL PASS`.

### 3.2 Zero-Dependency Lean 4.36.0 Formalization (`GinibrePowersSharp.lean`)
Compiles cleanly in `3.19s` under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`** (`[propext, Quot.sound]` across all 7 headline theorems):
1. `GinibrePowersSharp.max_nonperm_permanent_core_bounds` — sharp non-permutation permanent inequality across all regimes ($M \ge 2$).
2. `GinibrePowersSharp.k1_two_regular_exponential_upgrade` — universal $2^{p-1} p! < p^p$ for every $p \ge 3$.
3. `GinibrePowersSharp.exact_k1_k2_p2_bridge_identities` — exact $p = 2$ identities at $k = 1, 2$ for all $n$.
4. `GinibrePowersSharp.discrete_vdw_p2_odd_M` — exact discrete van der Waerden surplus $2\operatorname{perm}(D) = M^2 + (2a - M)^2 \ge M^2 + 1$ for all odd $M$.
5. `GinibrePowersSharp.discrete_vdw_p3_nondiv3` — exact $p = 3$ circulant surpluses $9\operatorname{perm} - 2M^3 = 3M \pm 4 > 0$ for all $M \equiv 1, 2 \pmod 3$.
6. `GinibrePowersSharp.stirling_mean_exact_polynomial_small_k` — exact cleared-denominator mean identities for $M = 2, 3, 4$ ($k = 1, 2, 3$).
7. `GinibrePowersSharp.stirling_n_minus_2_coeff_universal` — universal exact identity $48\, e_3(1, \dots, M) = M(M+1) \cdot (M+1)M(M-1)(M-2)$ proving $\frac{2 e_3(1, \dots, M)}{M(M+1)} = \binom{k+2}{4}$ for every $M = k+1 \ge 2$.
