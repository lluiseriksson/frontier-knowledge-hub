# Claw-Free Randić Index Infimum Improved to $2/9$ & Exact Telescoping Barrier Theorem (`arXiv:2612.04870`)

- **Source Paper:** Aleksandar Ilić, *A sharp lower bound for line graphs and counterexamples to two claw-free Randić conjectures*, `arXiv:2612.04870` (`math.CO`, Dec 2026).
- **Date:** 2026-12-04 (MSI `knowledge-scout`, Cycle #263)
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [verify_claw_free_randic_line_graphs.py](src/verify_claw_free_randic_line_graphs.py) (`python -W error`, `OVERALL: ALL PASS`, `elapsed_ms = 57`, SHA-256 `3a1b1d78c1acaa03ee6d625f3d487067207757aebe66fe66ed8ea1f2029c4d7b`).
  - Deterministic certificate: [claw_free_randic_line_graphs_cert.json](certificates/claw_free_randic_line_graphs_cert.json).
  - Constructive Lean 4.36.0 proof: [ClawFreeRandicLineGraphs.lean](lean/ClawFreeRandicLineGraphs.lean) (`20/20` theorems, zero external imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`).

---

## 1. Main New Results on Problem 3.5

In Problem 3.5 (`arXiv:2612.04870`, line 208), Ilić asks:
> *"Determine $\inf R(G)/|V(G)|$ over all connected claw-free graphs $G$; by Remark 3.4(b) it is at most $\sqrt{3} - \frac{3}{2} \approx 0.23205$."*

We **strictly improve** this upper bound all the way down to **$\frac{2}{9} \approx 0.22222$** via a depth-$L$ hierarchical multitree line-graph construction, **and** prove that **$\frac{2}{9}$ is the EXACT infimum** of the entire arbitrary-depth, arbitrary-ratio hierarchical multitree class via a 3-line telescoping identity!

### Theorem 1 (Depth-$L$ Hierarchical Claw-Free Multitree Construction — Improving Problem 3.5 to $2/9$)
Iterating Construction 3.1 to depth $L \ge 1$ with integer doubling ratio $c = 2$ at every level (each level-$(j-1)$ clique is partitioned into $M$ groups joined to level-$j$ cliques of double the group size, and every bottom-level-$L$ vertex carries one pendant vertex):
1. **Connected & Claw-Free:** For every vertex $v$ at every level $0 \le j \le L$, $N(v)$ is covered by **at most two cliques** (its own level-$j$ clique together with its parent group forms one clique, and its unique child block — or pendant vertex at level $L$ — forms the second clique). Hence $G^{(L)}_M$ is connected and claw-free (in fact the line graph of a depth-$(L+1)$ multitree).
2. **Exact Closed-Form Limit at Depth $L$:** As $M \to \infty$, all inter-level cross edges and pendant edges contribute $O(M^{-1/2}) \to 0$, yielding the exact rational limit
   $$\lim_{M \to \infty} \frac{R(G^{(L)}_M)}{|V(G^{(L)}_M)|} = \frac{\frac{1}{2} + \sum_{j=1}^L \frac{(2^j)^2}{2(2^{j-1} + 2^j)}}{\sum_{j=0}^{L-1} 2^j + 2 \cdot 2^L} = \frac{4 \cdot 2^L - 1}{6(3 \cdot 2^L - 1)} = \frac{2}{9} + \frac{1}{18(3 \cdot 2^L - 1)}.$$
3. **Strict Improvement Already at Depth $L = 2$:**
   - $L = 1$: $\frac{7}{30} \approx 0.23333$ (Ilić's 1-level optimum at $c = 1 + \sqrt{3}$ is $\sqrt{3} - \frac{3}{2} \approx 0.23205$).
   - **$L = 2$: $\frac{5}{22} \approx 0.22727 < \sqrt{3} - \frac{3}{2}$** (certified in pure integers: $(5/22 + 3/2)^2 = 361/121 < 363/121 = 3$!).
   - Explicitly certified finite witnesses (100% zero-float via exact `math.isqrt` upper bounds):
     - Depth-2 graph at $M = 15{,}000$ ($|V| = 18{,}562{,}500{,}000{,}000$) satisfies $R/|V| < \frac{232}{1000} < \sqrt{3} - \frac{3}{2}$ ($1732^2 = 2{,}999{,}824 < 3{,}000{,}000$).
     - Depth-3 graph at $M = 1{,}000{,}000$ satisfies $R/|V| < \frac{227}{1000} < \frac{5}{22}$.
   - Letting $L \to \infty$ gives:
     $$\inf_{\text{connected claw-free } G} \frac{R(G)}{|V(G)|} \le \frac{2}{9} \approx 0.22222 < 0.23205 \approx \sqrt{3} - \frac{3}{2}.$$

---

### Theorem 2 (Exact $2/9$ Telescoping Barrier Theorem — Sharpness Over the Entire Hierarchical Class)
For **every** depth $L \ge 1$ and **every** positive weight sequence $x_0, x_1, \dots, x_L > 0$, we have the **exact algebraic identity**:
$$\frac{1}{2} x_0 + \sum_{j=1}^L \frac{x_j^2}{2(x_{j-1} + x_j)} = \frac{2}{9}\left(\sum_{j=0}^{L-1} x_j + 2 x_L\right) + \frac{1}{18} x_0 + \sum_{j=1}^L \frac{(x_j - 2x_{j-1})^2}{18(x_{j-1} + x_j)} > \frac{2}{9}\left(\sum_{j=0}^{L-1} x_j + 2 x_L\right).$$
**Proof (1 line):** For all $x, y > 0$, $9y^2 - (8y - 4x)(x + y) = (y - 2x)^2 \ge 0$, so $\frac{y^2}{2(x+y)} = \frac{4}{9} y - \frac{2}{9} x + \frac{(y-2x)^2}{18(x+y)}$, which telescopes identically across $j = 1, \dots, L$!
Thus **$\frac{2}{9}$ is the exact infimum** of the entire arbitrary-depth, arbitrary-ratio hierarchical multitree class, and **$x_j = 2 x_{j-1}$ is the unique asymptotically optimal level ratio**!

---

### Result 3 (Smaller 1-Level Counterexample & Complete Exact Audit of Paper)
- **Smaller 1-Level Counterexample:** Generalizing $G_{s,k}$ ($|B_i| = 3k$) to $G_{s, k, b_0}$ ($|C_i| = k, |B_i| = b_0$, $|V| = s(k + 2b_0)$), our exact zero-float audit certifies **$G_{517, 603, 1672}$** of order **`2,040,599`** with $R(G)/|V| < 1/4$ — saving **`38,576` vertices** over Ilić's smallest symmetric $G_{545, 545}$ (`2,079,175`).
- **Complete Exact Audit of Paper's Results:**
  - Verified Ilić's exact threshold $k = 544$ (`2,071,552`, strictly $> 1/4$) vs $k = 545$ (`2,079,175`, strictly $< 1/4$) and $G_{576,576}$ (`2,322,432`, strictly in $(0.24951, 0.24952)$) with **zero floats**.
  - Verified Theorem 1.4 ($R(L(G)) \ge H(L(G)) \ge R'(L(G)) \ge n/2 \ge R(G)$, equality iff cycle) exhaustively on all **`264` connected $\delta \ge 2$ labeled graphs** on $n = 3, 4, 5$ (`16` cycle equalities, `248` strict non-cycles), Remark 2.2 ($K_{1,3}$), and Remark 3.4(b) ($c = 1, 2, 3, 4$).
  - Verified explicit 22-vertex Depth-2 graph connected and claw-free directly from its adjacency matrix.

---

## 2. Lean 4.36.0 Constructive Formalization (`20/20`, `2.23 s`, `0 Classical.choice`, `4` Axiom-Free)
[ClawFreeRandicLineGraphs.lean](lean/ClawFreeRandicLineGraphs.lean) formalizes `T1`–`T20`:
- `T1`–`T4`: Exact telescoping step identity $9y^2 - (8y - 4x)(x + y) = (y - 2x)^2$, step inequality, unique equality iff $y = 2x$, and arbitrary-depth $L$ global telescoping sum identity!
- `T5`–`T9`: Exact closed form for the depth-$L$ doubling family ($V(L) = 3 \cdot 2^L - 1$, $6R(L) = 4 \cdot 2^L - 1$), pure-integer certification that $5/22 < \sqrt{3} - 3/2$ and $232/1000 < \sqrt{3} - 3/2$, strict $2/9$ excess $1/(18(3\cdot 2^L - 1))$.
- `T10`–`T14`: Lemma 2.1 scalar inequalities, Theorem 1.4 edge double count, final cancellation, and 2-regular equality characterization.
- `T15`–`T20`: Two-clique neighborhood cover $\implies$ claw-free (`Bool` pigeonhole), Theorem 1.5 AM–GM bound $u v \ge 576$, Remark 3.4(b) threshold $c > 1$ & $13/56$ comparison, exact counterexample orders, and Remark 2.2 / $\Delta \ge 5$.
