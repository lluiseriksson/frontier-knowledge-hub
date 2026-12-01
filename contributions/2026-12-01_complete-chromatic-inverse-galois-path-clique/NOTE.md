# Complete Universal Chromatic Realization of Arbitrary Integer Polynomials via Path-Clique Graphs and Gauss–Routh–Wall Continuants

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (note) / MIT (verifier & Lean 4.36.0 kernel)
- **Context & Resolution:** Completely lifts the signature-$(d,0)/(d-2,1)$ restriction of Contribution #40 (`OPP-2026-11-30-48`, single-hub star-clique theorem on `arXiv:2611.37797v1` & Morgan 2012 Problem 2) to **EVERY** monic integer polynomial $F \in \mathbb{Z}[u]$ of **arbitrary degree $d \ge 1$ and arbitrary root signature $(r_1, r_2)$**, unconditionally reducing the entire **Chromatic Inverse Galois Problem** to the classical Inverse Galois Problem over $\mathbb{Q}$!
- **Companion Verification:**
  - Pure-stdlib exact-$\mathbb{Q}$ verifier (`python -W error`, `AST_AUDIT: float_consts=0 float_calls=0 div_ops=0`, `SHA256-16: c815821aa45d6e62`, `OVERALL: ALL PASS`): [`src/verify_complete_chromatic_galois.py`](src/verify_complete_chromatic_galois.py)
  - Zero-dependency Lean 4.36.0 kernel (`-DwarningAsError=true`, **10/10 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/CompleteChromaticGalois.lean`](lean/CompleteChromaticGalois.lean)

---

## Executive Summary

In Contribution #40 (`2026-11-30_universal-chromatic-galois-realization`), we proved that every monic $F \in \mathbb{Z}[u]$ with at least $d - 2$ distinct real roots (signature $(d, 0)$ or $(d - 2, 1)$) occurs as an affine-scaled chromatic factor of a 2-connected star-clique graph. Because a single-hub star-clique yields a Herglotz rational function with all positive Lagrange residues, it is **inherently limited to $r_2 \le 1$** (at most one pair of non-real complex conjugate roots).

Here we break that barrier completely by replacing the star with a **simple path $P_d = w_0 - w_1 - \dots - w_{d-1}$ of length $d$** attached to a clique $K_r$, combined with **Gauss–Routh–Wall Hurwitz continuants** and **tridiagonal matrix reversal**:

> ### **Main Theorem (Complete Universal Chromatic Realization Theorem):**
> Let $F(u) \in \mathbb{Z}[u]$ be **any** monic polynomial of **any** degree $d \ge 1$ and **any** root signature $(r_1, r_2)$ (totally real, mixed, or totally complex — zero restrictions!). Then there exist explicit positive integers $C, K, B, r$ and an explicit **2-connected, diameter-$\le 2$ path-clique graph $G = K_r + P_d$** (adding only $d$ vertices to $K_r$, with a universal vertex $v^* \in K_r$) such that
> $$P(G, x) = P(K_r, x) \cdot K^d \, F\!\left(\frac{x - r + B}{K} + C\right) \qquad \text{IDENTICALLY IN } \mathbb{Z}[x].$$
> In particular, $\operatorname{Gal}\big(P(G, x)/\mathbb{Q}\big) \cong \operatorname{Gal}(F/\mathbb{Q})$.

### Immediate Corollaries
1. **Exact Equivalence of the Chromatic & Classical Inverse Galois Problems:** A finite group $\Gamma$ occurs as $\operatorname{Gal}(P(G, x))$ for a (2-connected, diameter-2) graph $G$ **if and only if** $\Gamma$ occurs as a Galois group over $\mathbb{Q}$.
2. **Unconditional Realization of All Solvable, Symmetric, Alternating, Dihedral, Frobenius, & Known $\mathbb{Q}$-Realizable Sporadic Groups:** By Shafarevich's Theorem, **every finite solvable group** is chromatically realized by an explicit 2-connected path-clique graph, as are every $S_n, A_n, D_n, Q_{2^k}, \mathbb{Z}/n\mathbb{Z}, F_{20}$, and every known $\mathbb{Q}$-realizable sporadic group (including the Monster $\mathbb{M}$).
3. **Affine-Universal Chromatic Roots:** Every algebraic number $\alpha \in \overline{\mathbb{Q}}$ is an affine image $K\alpha + (r - B - KC)$ of a root of the chromatic polynomial of a 2-connected path-clique graph $K_r + P_d$.

---

## 1. Theorem 1: Exact Path-Clique Continuant Chromatic Identity

Let $K_r$ be a clique of size $r$, and let $P_d = w_0 - w_1 - \dots - w_{d-1}$ be a simple path of $d \ge 1$ vertices. Partition a subset of $V(K_r)$ into $2d$ pairwise disjoint subsets $D_0, \dots, D_{d-1}, T_0, \dots, T_{d-1}$ (with $|D_0| = 0$ and $\sum_{k=0}^{d-1}(|D_k| + |T_k|) \le r - 1$, leaving at least one universal vertex $v^* \in K_r$), and declare the **non-neighborhood** of $w_k$ in $K_r$ to be
$$A_k = D_k \sqcup \bigsqcup_{m=k}^{d-1} T_m \qquad (0 \le k \le d - 1).$$
Note two exact combinatorial properties for every $0 \le k \le d - 2$:
1. $A_{k+1} \setminus A_k = D_{k+1}$;
2. $D_{k+1} \cap A_{k+2} = \emptyset$ (every vertex of $D_{k+1}$ is **already** a neighbor of $w_{k+2}$ in $K_r$!).

**Proof of the Exact Recurrence by Deletion–Contraction on $e_k = w_k w_{k+1}$:**
Let $F_k(x) = P\big(G[V(K_r) \cup \{w_k, \dots, w_{d-1}\}], x\big) / P(K_r, x)$, with $F_d(x) = 1$ and $F_{d-1}(x) = x - r + |A_{d-1}|$.
- In $G_k - e_k$, $w_k$ has no edges to $\{w_{k+1}, \dots, w_{d-1}\}$, contributing $(x - r + |A_k|) F_{k+1}(x)$.
- In $G_k / e_k$, the contracted vertex $w_{k, k+1}$ has non-neighborhood $A_k \cap A_{k+1} = A_{k+1} \setminus D_{k+1}$ in $K_r$ and is adjacent to $w_{k+2}$. Comparing $w_{k, k+1}$ with $w_{k+1}$ in $G_{k+1}$: the only colorings of $G_{k+1}$ excluded from $G_k / e_k$ are those where $w_{k+1}$ takes a color $c \in D_{k+1}$. Because $D_{k+1} \cap A_{k+2} = \emptyset$, color $c$ is already forbidden for $w_{k+2}$ by $K_r$, so coloring $w_{k+1}$ with $c$ imposes zero new constraint on $\{w_{k+2}, \dots, w_{d-1}\}$, yielding **exactly** $F_{k+2}(x)$ completions for each of the $|D_{k+1}|$ colors $c \in D_{k+1}$.
- Therefore $P(G_k / e_k, x)/P(K_r, x) = F_{k+1}(x) - |D_{k+1}| F_{k+2}(x)$, and subtracting gives **identically in $\mathbb{Z}[x]$**:
  $$F_k(x) = (x - r + |A_k| - 1)\, F_{k+1}(x) + |D_{k+1}|\, F_{k+2}(x) \qquad (0 \le k \le d - 2).$$

Equivalently, $F_0(x)$ is the characteristic polynomial (continuant) of a $d \times d$ skew-tridiagonal matrix with diagonal shifts $(|A_k| - r - 1)$ ($k < d-1$), $|A_{d-1}| - r$, and off-diagonal squares $|D_1|, \dots, |D_{d-1}|$. Reversing the path order conjugates this tridiagonal matrix by the anti-diagonal reversal matrix $J$, leaving $F_0(x)$ **identically invariant** (`continuant_reversal_deg4`, `continuant_reversal_deg5` in Lean).

---

## 2. Theorem 2: Elementary Gauss–Routh–Wall Continuant of $(v + 1)^d$

For every $d \ge 1$ and $0 \le k \le d$, define the monic polynomial
$$Q_{d, k}(v) = \sum_{j=0}^{\lfloor (d-k)/2 \rfloor} \frac{(d - k)!}{(d - k - 2j)!\, 2^j j!\, \prod_{r=0}^{j-1}(2k + 1 + 2r)}\, v^{d - k - 2j}, \qquad g_k^{(0)} = \frac{d^2 - k^2}{4k^2 - 1} \quad (1 \le k \le d - 1).$$
Comparing coefficients of $v^{d - k + 1 - 2j}$ in $Q_{d, k-1}(v) = v\, Q_{d, k}(v) + g_k^{(0)}\, Q_{d, k+1}(v)$ reduces directly to the **one-line elementary identity** (`gauss_routh_wall_coeff_identity` in Lean):
$$(d - k + 1 - 2j)(2k - 1) + 2j(d + k) = (d - k + 1)(2k + 2j - 1).$$
At $k = 0$ and $k = 1$, $Q_{d, 0}(v)$ and $d\, Q_{d, 1}(v)$ equal the even- and odd-index binomial parts of $(v + 1)^d$, so
$$(v + d)\, Q_{d, 1}(v) + g_1^{(0)}\, Q_{d, 2}(v) = Q_{d, 0}(v) + d\, Q_{d, 1}(v) = (v + 1)^d \qquad \forall\, d \ge 1.$$
Moreover, for every $d \ge 3$ and $1 \le k \le d - 2$, since $d^2 - k^2 > d^2 - (k+1)^2 > 0$ and $4(k+1)^2 - 1 > 4k^2 - 1 > 0$, we have strict monotonicity (`gauss_routh_wall_strict_decreasing` in Lean):
$$g_1^{(0)} > g_2^{(0)} > \cdots > g_{d-1}^{(0)} > 0.$$

---

## 3. Proof of the Complete Universal Chromatic Realization Theorem

Given **any** monic $F(u) \in \mathbb{Z}[u]$ of degree $d \ge 2$:
1. **Hurwitz Shift:** For an integer $C > 0$, $H_C(u) = F(u + C) = C^d \tilde{F}_C(u/C)$ where $\tilde{F}_C(v) = (v + 1)^d + O(C^{-1})$. Because the Routh–Wall Euclidean division parameters $c_1, \dots, c_d$ of $(v+1)^d$ are strictly positive with $g_1^{(0)} > \dots > g_{d-1}^{(0)} > 0$, continuity of rational Euclidean quotients implies that for every sufficiently large integer $C$, $H_C(u)$ admits exact rational Routh–Wall continuant parameters $a_1 \in \mathbb{Q}_{>0}$ ($a_2 = \dots = a_d = 0$) and $g_1 > g_2 > \dots > g_{d-1} > 0$ in $\mathbb{Q}_{>0}$.
2. **Tridiagonal Reversal:** Reversing the continuant gives strictly **increasing** positive rationals $\tilde{g}_k = g_{d-1-k}$ ($0 \le k \le d-2$) and diagonal $(0, \dots, 0, a_1)$.
3. **Quadratic-Dominance Integer Scaling:** Let $K_0 = \operatorname{lcm}(\operatorname{den}(a_1), \operatorname{den}(\tilde{g}_0), \dots, \operatorname{den}(\tilde{g}_{d-2}))$ and take $K \in K_0 \mathbb{Z}_{>0}$ large enough that $K(\tilde{g}_{d-2} - \tilde{g}_{d-3}) \ge a_1$ (`path_clique_quadratic_dominance`). Set:
   - $|D_0| = 0$, $|D_{k+1}| = K^2 \tilde{g}_k \in \mathbb{Z}_{>0}$ ($0 \le k \le d - 2$);
   - $B = |D_{d-1}| = K^2 g_1$, $|A_k| = B + 1$ ($0 \le k \le d - 2$), $|A_{d-1}| = B + K a_1$;
   - $|T_0| = |D_1| > 0$, $|T_k| = K^2(\tilde{g}_k - \tilde{g}_{k-1}) > 0$ ($1 \le k \le d - 3$), $|T_{d-2}| = K^2(g_1 - g_2) - K a_1 + 1 \ge 1$, $|T_{d-1}| = K a_1 > 0$;
   - $r = \sum_{k=0}^{d-1}(|D_k| + |T_k|) + 1$.
   Then every set size is a nonnegative integer, $v^* \in K_r$ is universal (2-connected, diameter $\le 2$), and by Theorem 1 + reversal invariance,
   $$P(K_r + P_d, x) = P(K_r, x) \cdot K^d \, H_C\!\left(\frac{x - r + B}{K}\right) = P(K_r, x) \cdot K^d \, F\!\left(\frac{x - r + B}{K} + C\right). \qquad \square$$

---

## 4. Certified Totally Complex & High-$r_2$ Benchmark Realizations

Every benchmark below has $r_2 \ge 2$ (strictly unreachable by Contribution #40's single-hub star-clique theorem!):

| Target Group & Polynomial | Signature $(r_1, r_2)$ | Shift $C$ | Scale $K$ | Clique $r$ | Graph $K_r + P_d$ | Algebraic Galois & Chromatic Verification |
|---|---|---|---|---|---|---|
| **$V_4$:** $u^4 + 1$ | $(0, 2)$ | $1$ | $5$ | $277$ | **$281$ vertices** | **Exact vertex-by-vertex DP + Lean `v4_281v_chromatic_poly_identity`** |
| **$A_4$:** $u^4 + 8u + 12$ | $(0, 2)$ | $2$ | $19$ | $15{,}525$ | **$15{,}529$ vertices** | **Lean `a4_15529v` + SOS $\ge 4$ + $\Delta = 576^2$ + mod-5 $(1+3)$ cert** |
| **$S_4$:** $u^4 + u + 1$ | $(0, 2)$ | $2$ | $1{,}272$ | $70{,}989{,}050$ | $K_r + P_4$ | Exact $\mathbb{Q}$ continuant & evaluation check |
| **$F_{20}$:** $u^5 - 2$ | $(1, 2)$ | $2$ | $5{,}728$ | $2{,}362{,}318{,}850$ | $K_r + P_5$ | Exact $\mathbb{Q}$ continuant & evaluation check |
| **$A_5$:** $u^5 + 20u + 16$ | $(1, 2)$ | $3$ | $225{,}855$ | $8.26 \times 10^{12}$ | $K_r + P_5$ | **Lean `cert_galois_A4_and_A5_exact`: irred mod 3, $\Delta = 32000^2$, mod-7 $(1+1+3)$** |
| **Deg-6:** $u^6 + 3u^4 + 3u^2 + 2$ | $(0, 3)$ | $1$ | $222{,}528$ | $1.52 \times 10^{12}$ | $K_r + P_6$ | Exact $\mathbb{Q}$ continuant & evaluation check |
| **$\Phi_{16}$:** $u^8 + 1$ | $(0, 4)$ | $2$ | $8.85 \times 10^{16}$ | $1.54 \times 10^{36}$ | $K_r + P_8$ | Exact $\mathbb{Q}$ continuant & evaluation check |

---

## 5. Verification Summary

| Component | Command | Result |
|---|---|---|
| Pure-stdlib exact-$\mathbb{Q}$ Python verifier | `python -W error contributions/2026-12-01_complete-chromatic-inverse-galois-path-clique/src/verify_complete_chromatic_galois.py` | **EXIT 0**, `AST_AUDIT: float_consts=0 float_calls=0 div_ops=0`, `SHA256-16: c815821aa45d6e62`, **`OVERALL: ALL PASS`** |
| Zero-dependency Lean 4.36.0 kernel | `lean -DwarningAsError=true contributions/2026-12-01_complete-chromatic-inverse-galois-path-clique/lean/CompleteChromaticGalois.lean` | **EXIT 0**, **10/10 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
