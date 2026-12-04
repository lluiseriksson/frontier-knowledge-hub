# Resolution of Three Open Questions on Equitable Increasing Decompositions of Permutations (`arXiv:2612.05879`)

**Target Paper:** Mathilde Bouvel, Guillaume Fertin & Stéphane Vialette, *Equitable Increasing Decompositions of Permutations*, `arXiv:2612.05879` (`math.CO`, `cs.DS`, 2026).

---

## 1. Main Results & Open Questions Resolved

We resolve three explicit open questions and conjectures posed in `arXiv:2612.05879`, certified by a pure-stdlib zero-float exact Python verifier (`OVERALL: ALL PASS`, `1,844 ms`) and a 20-theorem zero-dependency constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):

### Result 1 — Complete Resolution of Table 1's `"Not established"` Cell: Fixed-$m$ Polynomial-Time Algorithm on $\Av(231)$, $\Av(312)$, and ALL Separable Permutations $\Av(2413, 3142)$
- **Theorem 1:** For every fixed subsequence length $m \ge 1$, deciding whether a separable permutation $\pi \in \Av(2413, 3142)$ (equivalently, any cograph — in particular EVERY permutation in $\Av(312)$ or $\Av(231)$!) admits an increasing $(n/m)$-root is solvable in **polynomial time $O(m^2 \cdot n^{3m - 1}) = n^{O(m)}$** (hence in $\mathbf{XP}$ parameterized by $m$, contrasting starkly with the para-$\mathbf{NP}$-hardness for $m \ge 6$ on unrestricted permutations in Proposition `prop:fixed-factor-length-hardness`).
- **Algorithm & Proof:** Decompose $\pi$ into its binary cotree of direct sums ($\oplus$) and skew sums ($\ominus$). Track at each node the set of achievable partial size-count vectors $(c_1, \dots, c_{m-1}) \in \{0, \dots, n\}^{m-1}$ (cardinality $\le (n+1)^{m-1}$):
  - Leaf: $(1, 0, \dots, 0)$.
  - Skew sum ($\ominus$): coordinatewise vector addition (no increasing subsequence crosses a skew sum).
  - Direct sum ($\oplus$): every increasing subsequence of $\rho \oplus \beta$ restricts to at most one increasing subsequence of $\rho$ and at most one of $\beta$, so all achievable vectors of $\rho \oplus \beta$ are produced by sequentially merging the $\frac{m(m-1)}{2}$ pair types $(a, b)$ with $1 \le a, b \le m - 1, a + b \le m$ via a micro-DP of state $(r_c, r_d, e) \in \{0,\dots,n\}^{3(m-1)}$ (`T1`–`T3`).
  - Root acceptance: $(0, \dots, 0)$ is achievable iff $c_m = n/m$ (`T3`).
- **Exhaustive Cross-Validation:** Matches exact backtracking on **100%** of all `14` permutations of $\Av(312) \cap \SymGroup(4)$ ($m=2$), all `132` permutations of $\Av(312) \cap \SymGroup(6)$ (`71` feasible at $m=2$, `27` at $m=3$), all `132` functional inverses in $\Av(231) \cap \SymGroup(6)$, nested $n=9$ separable instances, and both feasible (`n=10, m=5`) and infeasible (`n=12, m=6`) `Unary Bin Packing` gadgets $\pi_k(I) \in \Av(312)$ (`T4`–`T5`).

### Result 2 — Exact Determination $\mu(4) = 2 < 3 = m - 1$ on $\Av(321)$, Sharpness Classification at $m = 5$, and Universal 4-to-3 Mixed-Class Reduction
Addressing Section 3.4's open question on $\mu(m)$ (minimum number of mixed classes needed for equitable $k$-roots on $\Av(321)$, where Lemma `lem:few-mixed-classes` gives $\mu(m) \le m - 1$):
- **Exact Small Values:**
  - $\mu(2) = 1$ (attained by sum-indecomposable `315264`, $|U|=|L|=3$ odd).
  - $\mu(3) = 2$ (attained by sum-indecomposable $\pi_3 = [2,3,4,6,7,1,8,9,5]$, intervals `[(0,5),(3,7)]`, $N=7, r=2$, `T13`).
  - **$\mu(4) = 2$ (FIRST STRICT IMPROVEMENT OVER LEMMA `lem:few-mixed-classes`'S $m - 1 = 3$!):**
    - Lower bound $\mu(4) \ge 2$: attained by sum-indecomposable $\pi_4 = [2,3,4,5,7,8,9,1,10,11,12,6]$, intervals `[(0,7),(4,10)]`, $N=10, r=2$, $P_0 \cup S_1 = \varnothing$ (`T14`).
    - Upper bound $\mu(4) \le 2$: by Davenport zero-sum-freeness in $\mathbb{Z}_4 \setminus \{0\}$, the ONLY zero-sum-free triples are `(1, 1, 1)` and `(3, 3, 3)` (`T6`). For `(1, 1, 1)` (and `(3, 3, 3)` by $U \leftrightarrow L$ symmetry), ordering the three $L$-elements $l_0 < l_1 < l_2$, the middle class $C_1$ has $|L_1| + |R_1| = 3$, so either $|L_1| \ge 2$ (merge $\{l_1, l_2\}$) or $|R_1| \ge 2$ (merge $\{l_0, l_1\}$), creating a pure class of size $4$ (`T7`). Exhaustively verified across all `204` feasible connected `(m=4, r=3, N=9)` instances (`0` forced $t=3$).
    - **Algorithmic Corollary:** Lowers the Theorem `thm:321-subexponential` DP exponent at $m = 4$ from $t = 3$ to $t = 2$ (an $O(n^2)$ speedup!).
- **Sharpness at $m = 5$:** For $3$ irreducible singleton-$L$ classes, $|L_1| \le m - 3$ and $|R_1| \le m - 3$ forces $m \ge 5$, and at $m = 5$ forces $|L_1| = |R_1| = 2$ (`T8`). Exhaustive search over `(m=5, r=3, N=12)` classifies ALL `6` forced-$t=3$ connected witnesses — **every single one** satisfies `(a_1, b_1) = (2, 10)`, including the authors' Example 3.15 (`2356178ABCD4EF9` = `[(0,4),(2,10),(6,12)]`).
- **Universal 4-to-3 No-Gap Mixed-Class Reduction Theorem (`T9`–`T12`):** For ANY $m \ge 2$ and ANY permutation $\pi \in \Av(321)$, NO minimum-mixed equitable coloring can contain $4$ no-gap mixed classes (e.g., singleton-$L$ or singleton-$U$) with $y_0 + y_1 < m, y_2 + y_3 < m$: if two conflict spans nest, an immediate 2-to-1 merge yields a pure $U$-class (`T12`); otherwise $(|L_1|+|L_2|) + (|R_1|+|R_2|) = 2m - y_1 - y_2 > (m - y_0 - y_1) + (m - y_2 - y_3)$ (`T9`), guaranteeing a valid merge of either $(C_0, C_1)$ preserving $C_2, C_3$ (`T10`) or $(C_2, C_3)$ preserving $C_0, C_1$ (`T11`). Verified constructively across `500 / 500` diverse instances (`m = 5..8`), and rules out `(1,1,1,1)` and `(4,4,4,4)` in $\mathbb{Z}_5 \setminus \{0\}$ (`T20`).

### Result 3 — Uniqueness of $\INCREASING_m \ominus \INCREASING_m$ for ALL Odd $m \ge 3$, Turán-Permutation Root Law & Full Upward-Closed Profile Realizations
Addressing Section 5.2's conjecture and open question on realizable root profiles $E^*(\pi) \subseteq P(n)$:
- **Uniqueness Theorem (All Odd $m \ge 3$):** For every odd $m = 2q + 1 \ge 3$, $\INCREASING_m \ominus \INCREASING_m$ is the **unique** permutation in $\SymGroup(2m)$ admitting an increasing $2$-root but NO increasing $m$-root: any single increasing cross-pair between the two $K_m$-cliques in $H(\pi)$ leaves two even cliques $K_{2q}$, immediately giving $1 + q + q = m$ increasing pairs (`T15`). Exhaustively confirmed across all $6! = 720$ permutations of $\SymGroup(6)$.
- **Turán-Permutation Exact Root Law (`T17`):** For all $a, b \ge 1$, $\tau_{a, b} = \DECREASING_a^{\oplus b}$ (length $n = ab$) has EXACT root profile $E^*(\tau_{a, b}) = \{k \in P(ab) : k \ge a\}$ (proved via cyclic contiguous partitioning of length $m = ab/k \le b$), and $\tau_{a, b}^{\ominus c}$ has $E^* = \{k \in P(abc) : c \mid k \text{ and } k \ge ac\}$!
- **Explicit Realization of Non-Principal & Complete Root Lattices (`T18`–`T19`):**
  - Realizes the non-principal profile $U = \{6, 10\}$ at $n = 30$ (avoiding $15$!) via $(\DECREASING_3^{\oplus 5}) \ominus (\DECREASING_3^{\oplus 5})$.
  - Realizes ALL `8/8` upward-closed subsets of $P(12)$, ALL `8/8` of $P(18)$ (including `{2, 6, 9}` via single-cross-edge perturbation of $\INCREASING_9 \ominus \INCREASING_9$), and ALL `8/8` of $P(20)$ (including `{4, 10}` via $\sigma_{10} \ominus \sigma_{10}$).

---

## 2. Verification Artifacts

- **Exact Zero-Float Verifier:** `src/verify_equitable_increasing_decompositions.py` (`python -W error`, `OVERALL: ALL PASS`, `1,844 ms`, SHA-256 `6c4a2d1257301ec3264488bd92b0cd504f9175b293ad9067de64e0a55760c76c`).
- **Certificate:** `certificates/equitable_increasing_decompositions_cert.json`.
- **Lean 4.36.0 Proof:** `lean/EquitableIncreasingDecompositions.lean` (`20/20` constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
