# 4x Degree-Bound Collapse, 4x Anticomplete Sharpening, and Super-Exponential LP-Duality Collapse in Degree-Bounded Graphs (`arXiv:2611.41156`)

- **Target paper:** István Tomon (Umeå University), *"Independent sets in degree-bounded graphs"* (`arXiv:2611.41156`, Dec 2026).
- **Hub reference:** Sweep #196, Contribution #181, `OPP-2026-12-02-220`.
- **Verification:** Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier [`src/verify_degree_bounded_indep_sharp.py`](src/verify_degree_bounded_indep_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `f4a2dc6ee9a8107b0202d3bd91182679774aafbb2afd8689c38a9025fc27b33c`, [`certificates/degree_bounded_indep_sharp_cert.json`](certificates/degree_bounded_indep_sharp_cert.json)) + zero-dependency Lean 4.36.0 proof [`lean/DegreeBoundedIndepSharp.lean`](lean/DegreeBoundedIndepSharp.lean) (`12/12` theorems, `5/12` zero-axiom, `0 Classical.choice`, `0 sorry`, `0 warnings`, `2.30s`).

---

## Executive Summary

Tomon (`arXiv:2611.41156`) proved that bipartite degree-bounded graphs contain anticomplete pairs of size $(|A||B|)^{1-o(1)}$ (while constructing counterexamples with $\db(G) \le 28$ and $|X||Y| \le 4n^2/r = O_c(n^2/\log\log n)$) and settled Du–McCarty's Problem 3.9 by showing $\chi(G) = n^{o(1)}$ for $K_r$-free degree-bounded graphs via LP-duality hypergraph lemmas.

We establish **four unconditional sharpenings** across all four core technical modules of the paper:

| Result in `arXiv:2611.41156` | Paper Bound | **Our Unconditional Sharpening** | Improvement |
|---|---|---|---|
| **Theorem 2 / Lemma 4.1** ($\db(G)$) | $\db(G) \le 28$ | **$\db(G) < 9$** (unchanged $\kappa = 2$), **$< 8$** ($\kappa = 3$), **$< 7$** ($\kappa = 6$), **$\le 6 + \varepsilon$** ($\kappa \to \infty$) | **$3.11\times$–$4.0\times$ collapse** |
| **Theorem 2 / Lemma 4.2** (anticomplete) | $|X||Y| \le 4n^2/r$ | **$|X||Y| < n^2/r$** ($\forall r \ge 2$, $t_1 = 200r^4$); **$< 2n^2/(r-1)$** (unchanged $t_1$) | **$4.0\times$** (`2.0x` unchanged) |
| **Lemma 3.2** (non-bipartite construction) | $O(n^{1 - c/3}\log n)$ at $\db \le 6$ | **$O(n^{1 - c/2}\log n)$** at identical $\db \le 6$; **$O(n^{1 - \frac{k_2-1}{k_2}c}\log n)$** at $\db \le 2(k_2+1)$ | **$1.5\times$ deficit** (approaches $1 - c$) |
| **Lemma 5.4 (`lemma:k-property`)** $C(k)$ | $\Omega((4k)^k)$ ($16(4k)^k$) | **$4 \cdot 6^k$** ($p = 1/(2D)$) and **$12 \cdot 5^k$** ($p = 2/(3D)$, beats $4\cdot 6^k$ for $k \ge 7$) | **Super-exponential $\Omega(k^k)$** ($1.43\times 10^9\times$ at $k=10$) |
| **Lemma 6.4 (`lemma:stable`)** $C_1(k)$ | $\frac{1}{2}(1000k)^k k^{k+1}$ | **$(512 + 2k)^k$** with **absolute constant $c_1 = 1/8$** | **Super-exponential $\Omega(k^{k+1} 500^k)$** ($2.75\times 10^{23}\times$ at $k=10$) |

---

## Theorem 1 — 4x Degree-Bound Collapse ($\db(G): 28 \to 7$) & 4x Anticomplete-Pair Sharpening ($4n^2/r \to n^2/r$)

### 1.1 Lemma 4.1: Cutting $\db(G)$ from $28$ to $< 9$ (Unchanged $\kappa = 2$) and $< 7$ ($\kappa = 6$)
For $S \subseteq A, T \subseteq B$ with $a = |S| \le b = |T|$ and total size $s = a + b$, three sharp refinements remove $75\%$ of the edge budget in Lemma 4.1:

1. **Sharp Lonely-Tail Bound (`lonely_tail_sharp_bound`):** Since $X_i \le \min\{a, n_i\}$ for every $i \ge i_0 - 1$ and $n_{i_0} \le b$, we have $X_{i_0 - 1} \le a$, $X_{i_0} \le a$, and $\sum_{i = i_0 + 1}^r X_i \le \sum_{i = i_0 + 1}^r n_i \le \frac{b}{t_1 - 1}$. Using $2a \le a + b = s$,
   $$X_J \le 2a + \frac{b}{t_1 - 1} \le \left(1 + \frac{1}{t_1 - 1}\right) s$$
   (vs. Tomon's $3|T| \le 3s$).
2. **Balanced Vandermonde + AM-GM Union Bound (`am_gm_four_ab_le_sq`, `scale_exponent_negativity`):** Summing over all pairs $(S, T)$ with $|S| + |T| = s$ uses Vandermonde's identity $\sum_{a+b=s} \binom{n}{a}\binom{n}{b} = \binom{2n}{s} \le \left(\frac{2en}{s}\right)^s$ and AM-GM $ab \le s^2/4$. For scale growth $t_{i+1} = t_i^\kappa$ ($\kappa \ge 2$, preserving $r = \Theta_{c,\kappa}(\log\log n)$) and $q = \lceil \alpha s \rceil$, $s \le 2b < 2n/t^\kappa$ yields per-size union-bound base
   $$B(\kappa, \alpha, t_1) = 2e \left(\frac{e t_1}{4\alpha(t_1 - 1)}\right)^\alpha 2^{\alpha - 1} t_1^{\alpha - \kappa(\alpha - 1)},$$
   whose $t_1$-exponent $\alpha - \kappa(\alpha - 1)$ is strictly negative whenever **$\alpha > \frac{\kappa}{\kappa - 1}$** (vs. Tomon's $\alpha = 9$).
3. **Exact Zero-Float Certificates (`db_collapse_nine_eight_seven`):** Because $X_I < \lceil \alpha s \rceil$ implies $X_I < \alpha s$ strictly and non-lonely edges contribute $\le s$, we obtain $d(G[S,T]) = 2e/s < 2\big(2 + \frac{1}{t_1 - 1} + \alpha\big)$ with probability $> 1 - 2\sum_{s \ge 2}(1/4)^s = 5/6 > 3/4$:
   - **Unchanged $\kappa = 2$** ($\alpha = 12/5$, $t_1 = 2000$): $B < 1/4$, $\db(G) < 8.802 < \mathbf{9}$ (`3.11x`).
   - **$\kappa = 3$** ($\alpha = 19/10$, $t_1 = 1000$): $B < 1/4$, $\db(G) < 7.803 < \mathbf{8}$ (`3.50x`).
   - **$\kappa = 6$** ($\alpha = 7/5$, $t_1 = 1000$): $B < 1/4$, $\db(G) < 6.803 < \mathbf{7}$ (**`4.0x`**, approaching $6 + \varepsilon$ as $\kappa \to \infty$).

### 1.2 Lemma 4.2: Exact 4x Anticomplete-Pair Sharpening ($|X||Y| < n^2/r$)
In Lemma 4.2, because $X \subseteq A$ and $Y \subseteq B$ are anticomplete and the level-$r$ blocks form a matching of the $n_r$ level-$r$ intervals, **no level-$r$ block can intersect both $X$ and $Y$**. Hence $\alpha_r + \beta_r \le \mathbf{1}$ (`level_r_matching_budget`, halving Tomon's bound $2$). Furthermore $\alpha_1 + \beta_1 \ge \alpha + \beta \ge 2\sqrt{\alpha\beta}$.
- Even with Tomon's unchanged Hoeffding slack $1/r$, this immediately halves Lemma 4.2 to $|X||Y| < 2n^2/(r - 1)$.
- Taking Hoeffding slack $1/r^2$ (via $t_1 = 200r^4$, giving exponent $(2 - 400)n_i = -398 n_i$) yields $(r - 1)\alpha\beta + 2\sqrt{\alpha\beta} \le 1 + (r-1)/r^2$. Since $(2r - 1)^2 < 4r^3$ for every integer $r \ge 2$ (`anticomplete_4x_barrier`), $x = \sqrt{\alpha\beta} = 1/\sqrt{r}$ violates this inequality, certifying **$|X||Y| < n^2/r$** for all $r \ge 2$ (**`4.0x` sharper** than $4n^2/r$).

---

## Theorem 2 — Sharp Non-Bipartite Construction (Lemma 3.2)

In Lemma 3.2 ($G = G_1 \cup G_2$, $G_1$ = $n^{1-c}$ cliques of size $n^c$, $G_2 = G(n, p)$), any $C_4$-free $X$ has $m = |X| \le 3n^{1-c}$ and $e(G_1[X]) \le m$. Requiring $e(G_2[X]) < k_2 m$ gives union-bound exponent $k_2\beta - (k_2 - 1)c \le 0$ for $p = \delta n^{-1 + \beta}$.
- At Tomon's **identical $\db(G) \le 6$** ($k_2 = 2$), $p = \frac{1}{20}n^{-1 + c/2}$ satisfies $\frac{e^3 p^2 n m}{16} \le \frac{3e^3}{6400} < \frac{1}{100}$ (`simple_construction_k2_base`), improving anticomplete pairs from $O(n^{1 - c/3}\log n)$ to **$O(n^{1 - c/2}\log n)$** (`1.5x` larger deficit with zero increase in $\db(G)$!).
- For general $k_2 \ge 2$ (`simple_construction_deficit_dominance`, `simple_construction_db_floor`), $p = \frac{1}{8e}n^{-1 + \frac{k_2-1}{k_2}c}$ achieves $\db(G) \le 2(k_2 + 1)$ and anticomplete pairs $O(n^{1 - \frac{k_2-1}{k_2}c}\log n)$, approaching the edge-density barrier $n^{1-c}$.

---

## Theorem 3 & Theorem 4 — Super-Exponential Collapse of LP-Duality Hypergraph Constants (Lemmas 5.4 & 6.4)

1. **Lemma 5.4 (`lemma:k-property`, `k_property_constant_collapse`):** Keeping $\binom{k}{h}$, the factor $(pD)^{k-h} = \alpha^{k-h}$ (where $p = \alpha/D$), and the unordered-pair factor $1/2$ collapses $\sum_{h=2}^k \binom{k}{h}\alpha^{k-h} = (1+\alpha)^k - \alpha^k - k\alpha^{k-1} < (1+\alpha)^k$ via the exact Binomial Theorem, eliminating $k^k$ completely:
   - At $\alpha = 1/2$: $M \le 4\cdot 3^k n D^{k-1}$ and $C(k) \le \mathbf{4\cdot 6^k}$.
   - At $\alpha = 2/3$: $M \le 12\cdot (5/2)^k n D^{k-1}$ and $C(k) \le \mathbf{12\cdot 5^k}$ (strictly beating $4\cdot 6^k$ for all $k \ge 7$, and collapsing Tomon's $16(4k)^k$ by **$1.43\times 10^9\times$** at $k = 10$!).
2. **Lemma 6.4 (`lemma:stable`, `stable_lemma_universal_params`, `stable_lemma_constant_collapse`):** With $c_0 = \frac{1}{512 + 2k}$ and **absolute constant $c_1 = 1/8$** (eliminating Tomon's $c_1 = \frac{1}{4k^{k+1}}$ completely!), every condition of Lemma 6.4 holds simultaneously for all $k \ge 2$:
   - $(1 - p)^{(k+1)D} \ge 1 - (k+1)c_0 \ge 1/2$,
   - $\sum_{h=2}^k \binom{k}{h}c_0^{k-h} < (1 + c_0)^k < e^{1/2} < 2$,
   - $\E[Z] \le 2c_1^2 p^k M = \frac{1}{4}c_1 p^k M \le \frac{1}{2}\E[|\mathcal{F}'|]$,
   - $C_1(k) = c_0^{-k} = \mathbf{(512 + 2k)^k}$ satisfies both $\E[e(G[Y])] \le \E[|Y|]/2$ and $64c_0 \le 1/8$.
   This collapses Tomon's $C_1(k) \ge \frac{1}{2}(1000k)^k k^{k+1}$ by **`60x`** ($k=2$), **`1.79×10^6x`** ($k=4$), **`3.15×10^{11}x`** ($k=6$), and **`2.75×10^{23}x`** ($k=10$)!

---

## Reproducibility

```powershell
python -W error contributions/2026-12-02_degree_bounded_indep_sharp/src/verify_degree_bounded_indep_sharp.py
lean -DwarningAsError=true contributions/2026-12-02_degree_bounded_indep_sharp/lean/DegreeBoundedIndepSharp.lean
```
