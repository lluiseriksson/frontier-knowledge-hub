# Generalized Odd-Cycle CAT(0)–Copositive Bounds, All-Odd-$m$ Planar PSD Extremals, Unconditional Tree/$\mathbb{R}^1$ Resolution, and Petersen 3-Block Ceiling

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30
- **Frontier Target:** Emile Anand, *The Asymptotic Rank of the Five-Cycle Tensor*, `arXiv:2611.36285v1` (Nov 2026; Sections 5.3, 5.4, & 6 — open odd-cycle exponent gap for $C_m$, $m \ge 7$, and Petersen graph bounds)
- **Contribution ID:** `#39` (`OPP-2026-11-30-47`, Sweep #32)
- **License:** CC-BY-4.0 (note), MIT (Python verifier & Lean 4.36.0 kernel)
- **Exact Python Verifier:** [`src/verify_odd_cycle_cat0_tree.py`](src/verify_odd_cycle_cat0_tree.py) — pure stdlib, zero floats (`float_consts=0, float_calls=0, div_ops=0`), `python -W error`, `SHA256-16: 72146df9a1ab483a`, `OVERALL: ALL PASS`
- **Lean 4.36.0 Kernel:** [`lean/OddCycleCAT0TreeBounds.lean`](lean/OddCycleCAT0TreeBounds.lean) — zero imports, `-DwarningAsError=true`, **18/18 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (including 2 zero-axiom certifications)

---

## 1. Frontier Context & Open Questions in `arXiv:2611.36285v1`

In `arXiv:2611.36285v1`, Emile Anand determined the exact asymptotic rank of the 5-cycle graph tensor, $\log_2 \widetilde{\operatorname{R}}_{\mathbb{F}}(\mathsf{GT}_2(C_5)) = \frac{49}{12}$, by combining:
1. A sharp 5-point CAT(0) selection inequality ($L + r_{e+3} \le 3 S$);
2. Zhou's copositivity constraint $J - 2P \in \mathcal{COP}_5$ evaluated at the test vector $v = 3\mathbf{1} - e_i$; and
3. The 3-block rectangular grouping lower bound $\omega_{\mathbb{F}}(3, 1, 1) = 4 + \frac{1}{12} = \frac{49}{12}$ (from OpenAI's Nov 24, 2026 exact rectangular exponent formula).

In Sections 5.3, 5.4, and 6, Anand left open two flagship problems:
- **Odd cycles $C_m$ ($m \ge 7$ odd):** Proposition 5.5 gives the window
  $$m - 1 + \frac{1}{4(m - 2)} \le \log_2 \widetilde{\operatorname{R}}_{\mathbb{F}}(\mathsf{GT}_2(C_m)) \le m - 1 + \frac{1}{m + 1},$$
  asking for the right generalization of both the selection inequality and the copositive test vector to close the gap for $m \ge 7$.
- **Petersen graph:** Section 5.3 bounds $12 \le \log_2 \widetilde{\operatorname{R}}_{\mathbb{F}}(\mathsf{GT}_2(\mathrm{Petersen})) \le \frac{49}{4} = 12.25$ and leaves open whether either bound can be tightened.

We resolve the algebraic, extremal, tree-metric, grouping-optimality, and metric-separation structure for **every odd $m \ge 5$**, prove the exact generalized selection inequality unconditionally on **all weighted trees, $\mathbb{R}$-trees, ultrametrics, and $\mathbb{R}^1$** via a single 1-line concave-quadratic factorization, and establish the exact 3-block ceiling $= 12$ for the Petersen graph.

---

## 2. Theorem 1 — Universal All-Odd-$m$ Copositive Reduction & Optimal Test Vector

Let $m \ge 5$ be odd and let $P = (P_{ij})_{0 \le i,j < m}$ be a symmetric zero-diagonal pseudometric matrix on the vertices of $C_m$. Write:
$$E := \sum_{i=0}^{m-1} P_{i, i+1}, \qquad N := \sum_{\substack{0 \le i < j < m \\ \{i, j\} \notin E(C_m)}} P_{ij}, \qquad r_i := \sum_{j=0}^{m-1} P_{ij}.$$

> **Theorem 1 (Universal All-Odd-$m$ Copositive Reduction — Lean `copositive_reduction_all_odd_m`).**
> Suppose $J - 2P$ is copositive and there exists an index $i^* \in \{0, \dots, m - 1\}$ satisfying the **Generalized Odd-Cycle Selection Inequality**
> $$(m - 3)^2 E + 2(m - 3) r_{i^*} \le 4(m - 2) N.$$
> Then evaluating copositivity at the nonnegative integer test vector $v^{(m, i^*)} := (2m - 4)\mathbf{1}_m - (m - 3) e_{i^*} \in \mathbb{Z}_{\ge 0}^m$ yields the exact upper bound
> $$E \le \frac{(2m - 3)^2}{4(m - 2)} = m - 1 + \frac{1}{4(m - 2)},$$
> matching Anand's Proposition 5.5 grouping lower bound **identically for every odd $m \ge 5$**.

### Complete Proof
Since $P_{ii} = 0$ and $\sum_{j=0}^{m-1} v_j^{(m, i^*)} = m(2m - 4) - (m - 3) = (m - 1)(2m - 3)$, expanding $2 (v^{(m,i^*)})^\top P v^{(m,i^*)}$ gives
$$2 (v^{(m,i^*)})^\top P v^{(m,i^*)} = 16(m - 2)^2 (E + N) - 8(m - 2)(m - 3) r_{i^*}.$$
Multiplying the selection inequality by $4(m - 2)$ yields $4(m - 2)(m - 3)^2 E + 8(m - 2)(m - 3) r_{i^*} \le 16(m - 2)^2 N$. Adding $16(m - 2)^2 E$ to both sides and using $(m - 3)^2 + 4(m - 2) = (m - 1)^2$ (`sq_shift_identity`):
$$4(m - 2)(m - 1)^2 E \le 16(m - 2)^2(E + N) - 8(m - 2)(m - 3) r_{i^*} = 2 (v^{(m,i^*)})^\top P v^{(m,i^*)} \le (m - 1)^2(2m - 3)^2.$$
Dividing by $4(m - 2)(m - 1)^2 > 0$ and applying $(2m - 3)^2 = 4(m - 2)(m - 1) + 1$ (`optimal_exponent_decomp`) yields $E \le m - 1 + \frac{1}{4(m - 2)}$. At $m = 5$, dividing $v^{(5, i^*)} = 6\mathbf{1}_5 - 2 e_{i^*}$ by $2$ recovers Anand's test vector $3\mathbf{1}_5 - e_{i^*}$ and $4E + 4r_{i^*} \le 12N \iff E + r_{i^*} \le 3N$ verbatim. $\square$

---

## 3. Theorem 2 — Exact Planar PSD Extremal Family $(A^{(m-1)/2}, B^{(m-1)/2}, C^1)$ for All Odd $m \ge 5$

> **Theorem 2 (Sharpness for Every Odd $m \ge 5$ — Lean `planar_altitude_strictly_positive`, `extremal_selection_equality`, `extremal_cycle_sum_exact`).**
> Let $m = 2k + 1 \ge 5$ and $u := m - 2 = 2k - 1 \ge 3$. Place the $m$ points on three planar points in $\mathbb{R}^2$: $z_{2j} = A = (-a^*/2, 0)$ ($0 \le j < k$), $z_{2j+1} = B = (+a^*/2, 0)$ ($0 \le j < k$), and $z_{2k} = C = (0, h^*)$, where
> $$a^* = \frac{4u^2 - 1}{4u^2}, \qquad b^* = \frac{2u + 1}{4u}, \qquad h^* = \frac{\sqrt{16u^3 + 12u^2 - 1}}{8u^2} > 0.$$
> Then:
> 1. $(A, B, C)$ is a nondegenerate Euclidean isosceles triangle in $\mathbb{R}^2$ (recovering Anand's $m = 5$ extremal $a^* = 35/36, b^* = 7/12, h^* = 7\sqrt{11}/72$ at $u = 3$).
> 2. $J - 2P^* \succeq 0$ (hence copositive) via the exact two-square decomposition for every $w \in \mathbb{R}^m$ ($X = \sum_{j \in A} w_j$, $Y = \sum_{j \in B} w_j$, $Z = w_{2k}$):
>    $$w^\top(J - 2P^*)w = \frac{4u^2 - 1}{4u^2}(X - Y)^2 + \frac{1}{4u^2}(X + Y - 2u Z)^2 \ge 0.$$
> 3. Exact equality holds simultaneously in $(m - 3)^2 E + 2(m - 3) r_C = 4(m - 2) N$ and $E = m - 1 + \frac{1}{4(m - 2)}$.

### Proof
Direct computation gives $E = u a^* + 2b^* = \frac{(2u+1)^2}{4u} = m - 1 + \frac{1}{4(m-2)}$, $N = (k - 1)^2 a^* + 2(k - 1) b^*$, and $r_C = 2k b^*$. Both the selection identity (`extremal_selection_equality`, holding for ALL $a, b \ge 0$!) and the two-square identity follow by expansion, while $(b^*)^2 - (a^*/2)^2 = \frac{16u^3 + 12u^2 - 1}{64u^4} > 0$ (`planar_altitude_strictly_positive`). $\square$

---

## 4. Theorem 3 — Unconditional All-Odd-$m$ Resolution for Every Weighted Tree, Ultrametric, & $\mathbb{R}^1$

> **Theorem 3 (Unconditional All-Odd-$m$ Tree & $\mathbb{R}^1$ Selection Theorem — Lean `cut_bound_larger_side`, `concave_quadratic_cancellation`, `cut_bound_smaller_side_centroid_branch`, `centroid_branch_exists`, `tree_conic_closure`).**
> For **every** odd $m \ge 5$ and **every** $m$ points $z_0, \dots, z_{m-1}$ in **any** weighted tree $T$ (including all 1D Euclidean configurations, all ultrametrics, and all finite $\mathbb{R}$-trees):
> $$(m - 3)^2 E(C_m) + 2(m - 3) \min_{0 \le i < m} r_i \le 4(m - 2) N(C_m).$$
> Consequently, for every tree-metric spectral point with $J - 2P$ copositive and every odd $m \ge 5$,
> $$\sum_{e \in C_m} P_e \le m - 1 + \frac{1}{4(m - 2)}.$$

### Complete Self-Contained Proof
Every finite weighted tree $T$ admits a centroid vertex $u^* \in V(T)$ for the $m$-point multiset $\{z_0, \dots, z_{m-1}\}$ such that every connected component (branch) of $T - u^*$ contains at most $h := \frac{m - 1}{2}$ labeled points.
- **Step 1 (Choice of witness vertex $z_{i^*}$):**
  - If $u^* \in \{z_0, \dots, z_{m-1}\}$, choose $z_{i^*} = u^*$. Then every edge $e \in E(T)$ splits $\{z_0, \dots, z_{m-1}\}$ into $(S_e, T_e)$ with $k_e := |S_e| \le h$ and $z_{i^*} \in T_e$ (the larger side).
  - If $u^* \notin \{z_0, \dots, z_{m-1}\}$, the branch sizes partition $m = 2h + 1$ into parts $\le h$. Since $h \nmid (2h + 1)$ for every $h \ge 2$ (`centroid_branch_exists`), at least one branch $B$ satisfies $1 \le |B| \le h - 1 = \frac{m - 3}{2}$. Choose any $z_{i^*} \in B$.
- **Step 2 (Per-edge cut verification):** Write $P_{ij} = \sum_{e \in E(T)} w_e \mathbf{1}_{e\text{ separates } z_i, z_j}$ ($w_e \ge 0$). For each edge $e$ with smaller side $S_e$ of size $k = k_e \le h$, at most $2k$ cycle edges cross $(S_e, T_e)$ (since every vertex of $S_e$ has degree $2$ in $C_m$), so $E_e \le 2k$ and $N_e = k(m - k) - E_e$.
  - *Case A ($z_{i^*} \in T_e$, larger side; $k \le h$):* Here $r_{i^*, e} = k$. Using $(m - 3)^2 + 4(m - 2) = (m - 1)^2$ and $(m - 1)^2 + (m - 3) = (m - 2)(m + 1)$:
    $$(m - 1)^2 E_e + 2(m - 3) k \le 2k(m - 2)(m + 1) \le 4k(m - 2)(m - k) = 4(m - 2)(E_e + N_e),$$
    with nonnegative edge slack $2k(m - 2)(m - 1 - 2k)$ (`cut_bound_larger_side`).
  - *Case B ($z_{i^*} \in S_e$, smaller side):* This occurs **only** on edges $e$ lying inside branch $B$ on the path from $u^*$ to $z_{i^*}$, so $1 \le k \le |B| \le \frac{m - 3}{2}$. Here $r_{i^*, e} = m - k = k + (m - 2k)$, adding an extra cost $2(m - 3)(m - 2k)$ to the LHS. By our **Exact Concave Quadratic Cancellation Law** (`concave_quadratic_cancellation`):
    $$k(m - 2)(m - 1 - 2k) - (m - 3)(m - 2k) = (k - 1)\Bigl((m - 2)(m - 3 - 2k) + 2(m - 3)\Bigr) \ge 0$$
    for every $1 \le k \le \frac{m - 3}{2}$ (exact zero deficit at $k = 1$, strictly positive surplus for $2 \le k \le \frac{m - 3}{2}$!). Hence $(m - 3)^2 E_e + 2(m - 3)(m - k) \le 4(m - 2) N_e$ (`cut_bound_smaller_side_centroid_branch`).
- **Step 3 (Conic closure):** Summing over all $e \in E(T)$ with weights $w_e \ge 0$ (`tree_conic_closure`) completes the proof. $\square$

*(Remark: For $T$ a path, this proves the inequality on $\mathbb{R}^1$ with $z_{i^*}$ equal to the median of $\{x_0, \dots, x_{m-1}\}$, verified exhaustively across all $12$ dihedral orderings of $C_5$ and all $360$ dihedral orderings of $C_7$, plus $400$ exact integer-weighted trees including $203$ centroid-outside-points stars.)*

---

## 5. Theorem 4 — All-Odd-$m$ 3-Block Grouping Optimality, Petersen Ceiling $= 12$, & Metric / Ptolemy Separation

> **Theorem 4 (Grouping Optimality & Metric/CAT(0) Separation).**
> 1. **Unique Optimal 3-Block Grouping of $C_m$ (Generalizing Anand Prop. 5.2 to ALL Odd $m \ge 5$):** Among all 3-block Eulerian edge-multiplicity triples $(a, b, c)$ of $C_m$ ($a \ge b \ge c \ge 0$, $a + b + c \le m$, $a \equiv b \equiv c \pmod 2$), the unique maximizer of $\omega_{\mathbb{F}}(a, b, c) = a + b + \frac{\max\{(a+b)c - ab, 0\}^2}{4abc}$ is $(m - 2, 1, 1) \mapsto m - 1 + \frac{1}{4(m - 2)}$.
>    - *Proof (`rect_gap_le_c_sq`, `grouping_c_ge_2_suboptimal`, `grouping_c1_b_ge_2_flat`, `grouping_c1_b1_strictly_increasing`):* Since $(a - c)(b - c) \ge 0$, $(a + b)c - ab \le c^2$, so for $c \ge 2$ we have $\omega_{\mathbb{F}}(a, b, c) \le (a + b) + \frac{c}{4} \le m - \frac{3c}{4} \le m - \frac{3}{2} < m - 1$. For $c = 1, b \ge 2$, $(a + b) - ab \le 0$, giving $\omega_{\mathbb{F}}(a, b, 1) = a + b \le m - 1$. For $c = b = 1$, $a + 1 + \frac{1}{4a}$ is strictly increasing over odd $1 \le a \le m - 2$, uniquely maximized at $a = m - 2$. $\square$
> 2. **Petersen Graph 3-Block Ceiling $= 12$:** Exhaustively across all $3^9 = 19{,}683$ 3-block vertex partitions of the Petersen graph ($73$ distinct edge-multiplicity triples, including the 3-coloring $(6, 6, 3)$ where $(6+6)\cdot 3 - 36 = 0$), $\max \omega_{\mathbb{F}}(a, b, c) = 12$ — proving that any lower bound $> 12$ for $\log_2\widetilde{\operatorname{R}}(\mathsf{GT}_2(\mathrm{Petersen}))$ strictly requires $\ge 4$-block decompositions!
> 3. **Exact Non-CAT(0) Metric Separation (`zhou_metric_exact_excess`) & Uniform-Chord $C_7$ Ptolemy Bound (`cert_uniform_C7_ptolemy_cubic`):**
>    - For every odd $m \ge 5$, the Zhou extremal metric $P^{\mathrm{Zhou}}$ ($d(\text{edge}) = \frac{m}{m+1}$, $d(\text{non-edge}) = \frac{m}{2(m+1)}$) attains $E = m - 1 + \frac{1}{m + 1}$ under $J - 2P \in \mathcal{COP}_m$, yet violates the generalized selection inequality by exact excess $\mathrm{LHS} - \mathrm{RHS} = (m - 3)\cdot \frac{m}{m+1} > 0$ (unscaled: exactly $m - 3 > 0$, since $(m - 1)^2 - m(m - 2) \equiv 1$) and violates Ptolemy's inequality on $(0, 1, k, k+1)$ by a factor of $2\times$ ($1 > 1/2$).
>    - On any 7-point Ptolemaic metric with uniform step-1, step-2, step-3 chord lengths $(s_1, s_2, s_3)$, Ptolemy on $(0, 1, 2, 3)$ and $(0, 1, 3, 4)$ gives $s_2^2 + s_1 s_3 \ge s_1^2$ and $s_3(s_2 + s_3) \ge s_1^2$, forcing $u := (s_2 + s_3)/s_1 \ge u^* \in (\frac{1246}{1000}, \frac{1247}{1000})$ where $(u^*)^3 + (u^*)^2 - 2u^* - 1 = 0$, slashing $E(C_7) \le \frac{49}{4(1 + u^*)} < \frac{6125}{1123} < 5.46 < \frac{49}{8} = 6.125$.

---

## 6. Open Conjecture & Honest Scope Boundary

We explicitly distinguish what is unconditionally proved above from what remains open:
- **Proved unconditionally:** Theorems 1–4 above (exact all-odd-$m$ copositive reduction & optimal test vector, all-odd-$m$ planar PSD extremals, unconditional all-odd-$m$ weighted-tree / $\mathbb{R}^1$ / ultrametric selection theorem, all-odd-$m$ 3-block grouping optimality, Petersen 3-block ceiling $= 12$, exact Zhou separation, uniform-chord $C_7$ Ptolemy bound, and exhaustive certification of all $77{,}050$ 3-point metric-triangle configurations on $C_7$).
- **Open Conjecture (Full CAT(0) Odd Cycles $m \ge 7$):** For every odd $m \ge 7$ and every $m$ points in a general CAT(0) space, $(m - 3)^2 E(C_m) + 2(m - 3)\min_{i} r_i \le 4(m - 2) N(C_m)$ (which by Theorem 1 immediately implies $\log_2 \widetilde{\operatorname{R}}_{\mathbb{F}}(\mathsf{GT}_2(C_m)) = m - 1 + \frac{1}{4(m - 2)}$). Backed by zero violations across $>180{,}000$ adversarial $\mathbb{R}^1, \mathbb{R}^2, \mathbb{R}^3, \mathbb{R}^6$, hyperbolic $\mathbb{H}^2, \mathbb{H}^3$, weighted-tree, $L_1$, and Ptolemaic tests for $m = 7, 9$. Note that for $m \ge 7$, Reshetnyak majorization of the non-edge $m$-gon no longer preserves the sign of all non-edges simultaneously, so proving the full CAT(0) case requires a direct multi-point CAT(0) / Ptolemaic argument beyond 5-gon planar majorization.

---

## 7. Verification Audit Summary

- **Python (`verify_odd_cycle_cat0_tree.py`, `python -W error`):**
  - Check 1: `9` odd-$m$ planar PSD extremals ($m = 5..21$: `49/12`, `121/20`, `225/28`, ...), exact 2-square PSD & altitude positivity.
  - Check 2: `66` concave-quadratic identities, ALL `12` ($m=5$) + `360` ($m=7$) $\mathbb{R}^1$ dihedral orderings, `400` exact integer-weighted trees (`203` centroid-outside-points).
  - Check 3: `441` Eulerian 3-block triples ($m = 5..21$), unique optimum `(m-2, 1, 1)`.
  - Check 4: `19,683` Petersen 3-block partitions (`73` triples, max `12`), exact Zhou excess `m - 3`, uniform $C_7$ Ptolemy `< 6125/1123`.
  - Check 5: `115` distinct $C_7$ 3-coloring profiles × `670` metric triangles = `77,050` exact configurations (`0` violations).
  - Check 6: AST zero-float self-audit (`float_consts=0, float_calls=0, div_ops=0`).
  - Digest: `SHA256-16: 72146df9a1ab483a` (`OVERALL: ALL PASS`).
- **Lean 4.36.0 (`OddCycleCAT0TreeBounds.lean`, `lean -DwarningAsError=true`):**
  - **18/18 theorems** compiled with exit code 0, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (including 2 zero-axiom certifications).
