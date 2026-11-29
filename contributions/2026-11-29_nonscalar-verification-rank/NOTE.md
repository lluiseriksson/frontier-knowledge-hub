# Sharp Nonscalar Border-Rank Lower Bounds ($6 M_{\mathrm{ns}}$), Direct Quotient-Jet Parity, and Trilinear Slice-Rank Verification Barriers for `arXiv:2611.34814v1`

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Contact:** `editor@airr.science`  
**Date:** 2026-11-29  
**Target References:**
- X. Chen, *Deterministic Verification and Computation of Real Matrix Products Have the Same Arithmetic Exponent*, [`arXiv:2611.34814v1`](https://arxiv.org/abs/2611.34814v1) (Nov 2026).
- OpenAI Math, *Matrix Multiplication Border Rank / $\omega_{\mathbb{C}}$ Preprint* (Nov 24, 2026, `github.com/openai/math`).
- V. Baur, V. Strassen, *The complexity of partial derivatives*, Theor. Comput. Sci. **22** (1983), 317–330.
- L. Eriksson, [`contributions/2026-11-29_catalytic-quadratic-shear/`](../2026-11-29_catalytic-quadratic-shear/NOTE.md) & [`lluiseriksson/frontier-knowledge-hub`](https://github.com/lluiseriksson/frontier-knowledge-hub).

**License:** CC-BY-4.0 (text); MIT (Lean 4 formalization and Python verifier).  
**AI Assistance Disclosure:** Synthesized, formally verified in Lean 4.36.0, and certificate-checked with Google Antigravity under Lluis Eriksson's Frontier Research Lab protocol.

---

## Executive Summary

Xiangle Chen's recent preprint [`arXiv:2611.34814v1`](https://arxiv.org/abs/2611.34814v1) proves that any exact real decision tree of total cost $s$ (charging $1$ for every $+, -, \times, \div, =, <$) deciding $y = T(u, v)$ for a bilinear map $T : \mathbb{R}^p \times \mathbb{R}^q \to \mathbb{R}^m$ satisfies $\underline{\operatorname{rank}}_{\mathbb{R}}(T) \le 30 s$.

We sharpen this constant by **$5\times$** while upgrading the theorem to the strictly stronger **Ostrowski / nonscalar decision-tree model** (where all additions, subtractions, scalar multiplications, equality tests, and sign comparisons are completely free), and extend the framework to **trilinear ($k = 3$) and higher-order ($k$-linear) algebraic verification**:

1. **Sharp Nonscalar Bilinear Lower Bound $\underline{\operatorname{rank}}_{\mathbb{R}}(T) \le 6 M_{\mathrm{ns}}$ (Theorem 1):**
   Let $M_{\mathrm{ns}} = q_\times + q_\div$ be the maximum number of nonscalar multiplications and divisions along any path (with **unlimited free** $+, -, \text{scalar mul}, =, <$). By eliminating explicit construction of $P = \sum_{j=1}^{r_0} z_j^2$ (initializing reverse adjoints directly as $\bar{z}_j \mathrel{+}= 2 z_j$, which is linear and creates **0** bilinear products), tracking only nonscalar gates in reverse-mode AD over $\mathcal{R}_2 = \mathbb{R}[\alpha,\beta]/(\alpha^2,\beta^2)$, and differentiating divisions directly via $g \cdot v = u$ and $h := \bar{g}/v$, $\bar{v} \mathrel{-}= h \cdot g$ (2 forward + 4 reverse = **6** products per division, matching multiplication), we prove:
   $$\frac{1}{6}\,\underline{\operatorname{rank}}_{\mathbb{C}}(T) \;\le\; \frac{1}{6}\,\underline{\operatorname{rank}}_{\mathbb{R}}(T) \;\le\; M_{\mathrm{ns}}^{\mathrm{verify}}(T) \;\le\; \operatorname{rank}_{\mathbb{R}}(T).$$
   In particular, $\underline{\operatorname{rank}}_{\mathbb{R}}(T) \le 6 M_{\mathrm{ns}} \le 6 s$ ($5\times$ sharper than Chen's $30 s$ universally, and e.g. **$29.3\times$ sharper** on Strassen $2\times 2$ verification with redundant linear tests: $42$ vs. $1230$).
2. **Exact $k$-Variable Exterior Jet-Ring Quotient–Multiplication Parity (Theorem 2):**
   In $\mathcal{R}_k := \mathbb{R}[\alpha_1, \dots, \alpha_k] / (\alpha_1^2, \dots, \alpha_k^2)$, solving $g \cdot v = u$ at the top multilinear coefficient $[\alpha_1 \cdots \alpha_k]$ gives
   $$v_\emptyset g_{[k]} = u_{[k]} - g_\emptyset v_{[k]} - \sum_{\emptyset \neq S \subsetneq [k]} g_S v_{[k]\setminus S},$$
   proving that **both** multiplication and division introduce at most $2^k - 2$ partition-rank-1 cross-terms on forward and $2(2^k - 2)$ on reverse, for an exact nonscalar budget of **$3(2^k - 2)$** per gate ($6$ at $k = 2$, $18$ at $k = 3$).
3. **Order-$k$ Uniform-to-Mixed-Derivative Lemma & Trilinear Border Slice-Rank Barrier (Theorem 3):**
   - Using the $k$-th forward difference $\Delta_h^k \phi(a) = \sum_{j=0}^k (-1)^{k-j}\binom{k}{j}\phi(a + jh)$ ($h = (b-a)/k$, weight sum $\sum \binom{k}{j} = 2^k$) and exact subset-sum polarization
     $$k!\,\partial_{i_1}\cdots\partial_{i_k} = \sum_{\emptyset \neq S \subseteq [k]} (-1)^{k-|S|} \partial_{\sum_{r\in S} e_{i_r}}^k,$$
     any interval where $|\phi^{(k)}| > \tau$ and $|\phi| \le \delta$ has length $b - a < 2 k (\delta / \tau)^{1/k}$ (giving bad-set measure $O(\delta^{1/(2k)}) \to 0$ at $\tau = \delta^{1/2}$, generalizing Chen's Lemma 3 from $k=2$ to all $k \ge 1$).
   - For any trilinear map $y = T(u, v, w)$ (e.g. 3-matrix product $A B C = D$), differentiating $F(x, h(x)) = w_k$ three times yields the exact Faà di Bruno decomposition
     $$D^3 h[a, b, c] = -J^{-1}\Bigl(D^3 F[\tilde{a}, \tilde{b}, \tilde{c}] + D^2 F[(0, D^2 h[a,b]), \tilde{c}] + D^2 F[(0, D^2 h[a,c]), \tilde{b}] + D^2 F[(0, D^2 h[b,c]), \tilde{a}]\Bigr),$$
     bounding the border input-slice-rank by $18 M_{\mathrm{ns}} + 3 \cdot 6 M_{\mathrm{ns}} = \mathbf{36 M_{\mathrm{ns}}}$.

---

## 1. Proof of Theorem 1 (Exact Nonscalar Reverse-AD Accounting: `6 * M_ns`)

Follow Sections 4.1–4.3 of `arXiv:2611.34814v1` to obtain a sequence of perturbations $w_k \to 0$ and base points $x_k \in \operatorname{int} X$ where $F(x, h(x)) = w_k$ ($F := \partial_y P$, $P = \sum_{j=1}^{r_0} z_j^2$, $J = \partial_y F$ invertible) and $D^2 h(x_k)[a, b] \to T(U, V)$ where $a = (U, 0), b = (0, V)$, $L = Dh(x_k)$, and
$$D^2 h[a, b] = -J^{-1}\,D^2 F\bigl[(a, La), (b, Lb)\bigr].$$
Note two immediate structural eliminations compared to `arXiv:2611.34814v1`:
- Strict inequality tests ($<, >$) never enter $P = \sum_{j=1}^{r_0} z_j^2$.
- Computing $F = \partial_y P = 2 \sum_{j=1}^{r_0} z_j\,\partial_y z_j$ in reverse mode **never needs squaring gates $z_j^2$**: initializing each zero-test adjoint as $\bar{z}_j \mathrel{+}= 2 z_j$ is strictly $\mathbb{R}$-linear in $\mathcal{R}_2 = \mathbb{R}[\alpha,\beta]/(\alpha^2,\beta^2)$ and creates **0** bilinear cross-products.

Now evaluate the accepting path and its reverse-mode adjoint pass in $\mathcal{R}_2$ at input $(x_k, h(x_k)) + \alpha(a, La) + \beta(b, Lb)$:

| Gate Type | Forward $\mathcal{R}_2$ Cross-Products | Reverse Adjoint Update | Reverse $\mathcal{R}_2$ Cross-Products | Total Rank-1 Products |
|---|---:|---|---:|---:|
| Addition / subtraction $g = u \pm v$ | $0$ | $\bar{u} \mathrel{+}= \bar{g},\; \bar{v} \mathrel{\pm}= \bar{g}$ | $0$ | **$0$** |
| Scalar multiply $g = c \cdot u$ | $0$ | $\bar{u} \mathrel{+}= c \cdot \bar{g}$ | $0$ | **$0$** |
| Zero-test $z_j = 0$ / sign test $z_j > 0$ | $0$ | $\bar{z}_j \mathrel{+}= 2 z_j$ (zero-test) / none (sign) | $0$ | **$0$** |
| Multiplication $g = u \cdot v$ | $\le 2$ ($u_1 v_2, u_2 v_1$) | $\bar{u} \mathrel{+}= \bar{g} \cdot v,\; \bar{v} \mathrel{+}= \bar{g} \cdot u$ | $\le 4$ | **$\le 6$** |
| Squaring $g = u^2$ | $\le 1$ ($2 u_1 u_2$) | $\bar{u} \mathrel{+}= 2 \bar{g} \cdot u$ | $\le 2$ | **$\le 3$** |
| Division $g = u / v$ ($v_0 \neq 0$) | $\le 2$ via $g \cdot v = u$ | $h := \bar{g}/v;\; \bar{u} \mathrel{+}= h,\; \bar{v} \mathrel{-}= h \cdot g$ | $\le 4$ ($2$ for $h$, $2$ for $h \cdot g$) | **$\le 6$** |

**Exact Quotient-Jet Identity.** Since $g \cdot v = u$ in $\mathcal{R}_2$, comparing $\alpha\beta$-coefficients yields $v_0 g_3 + g_0 v_3 + g_1 v_2 + g_2 v_1 = u_3$, so
$$g_3 = \frac{1}{v_0}\bigl(u_3 - g_0 v_3 - g_1 v_2 - g_2 v_1\bigr),$$
creating only $2$ bilinear scalar products ($g_1 v_2$ and $g_2 v_1$). In the reverse pass, $h \cdot v = \bar{g}$ creates $\le 2$ products, and $h \cdot g$ satisfies $(h \cdot g) \cdot v^2 = \bar{g} \cdot u$ in $\mathcal{R}_2$ (validating the exact chain-rule adjoint $-\bar{g} u / v^2$) using $\le 2$ products.

Summing over the entire path gives at most $6(q_\times + q_\div) = 6 M_{\mathrm{ns}}$ scalar products $a_\ell(U) b_\ell(V)$ spanning all $m$ components of $D^2 F[(a, La), (b, Lb)]$ and hence $D^2 h(x_k)[a, b]$. Taking $k \to \infty$ gives $\underline{\operatorname{rank}}_{\mathbb{R}}(T) \le 6 M_{\mathrm{ns}}$. $\square$

---

## 2. Proof of Theorems 2 & 3 (Order-$k$ Jet Ring, Forward-Difference Lemma, & Trilinear `36 * M_ns` Barrier)

1. **Order-$k$ Quotient–Multiplication Parity:** In $\mathcal{R}_k = \mathbb{R}[\alpha_1,\dots,\alpha_k]/(\alpha_i^2)$, any $g = u / v$ satisfies $g \cdot v = u$, so
   $$v_\emptyset g_{[k]} = u_{[k]} - g_\emptyset v_{[k]} - \sum_{\emptyset \neq S \subsetneq [k]} g_S v_{[k]\setminus S}.$$
   Every cross-term $g_S v_{[k]\setminus S}$ factors across the nontrivial bipartition $(S, [k]\setminus S)$ of the $k$ input modes, giving at most $2^k - 2$ partition-rank-1 terms on forward and $2(2^k - 2)$ on reverse ($3(2^k - 2)$ total per nonscalar gate).
2. **Order-$k$ Forward-Difference Bound:** If $\phi \in C^k([a, b])$ satisfies $|\phi| \le \delta$ and $\phi^{(k)} > \tau > 0$ on $[a, b]$, setting $h = (b - a)/k$ yields
   $$\tau \left(\frac{b - a}{k}\right)^k < \int_{[0, h]^k} \phi^{(k)}(a + s_1 + \dots + s_k)\,ds = \Delta_h^k \phi(a) = \sum_{j=0}^k (-1)^{k-j}\binom{k}{j}\phi(a + j h) \le 2^k \delta,$$
   hence $b - a < 2 k (\delta / \tau)^{1/k}$. Combined with the $2^k - 1$ subset-sum polarization identity $k!\,\partial_{i_1}\cdots\partial_{i_k} = \sum_{\emptyset\neq S\subseteq[k]} (-1)^{k-|S|}\partial_{e_S}^k$ and uniform semialgebraic quantifier elimination, choosing $\tau = \delta^{1/2}$ bounds the bad-set measure by $C_k \delta^{1/(2k)} \to 0$.
3. **Trilinear Border Input-Slice-Rank ($k = 3$):** At $k = 3$, every nontrivial bipartition $(S, [3]\setminus S)$ isolates one input mode against the other two (slice-rank 1!). Differentiating $F(x, h(x)) = w_k$ three times gives $D^3 F[\tilde{a}, \tilde{b}, \tilde{c}]$ ($\le 3(2^3 - 2) M_{\mathrm{ns}} = 18 M_{\mathrm{ns}}$ slice-rank-1 terms) plus three Hessian couplings $D^2 F[(0, D^2 h[a,b]), \tilde{c}]$ (and cyclic permutations). Viewing $(0, D^2 h[a,b])$ as a $(U, V)$-vector and $\tilde{c}$ as a $W$-vector, Theorem 1 in $\mathcal{R}_2$ bounds each coupling by $\le 6 M_{\mathrm{ns}}$ slice-rank-1 terms of the form $f(U, V)\,\ell(W)\,\vec{c}$. Total:
   $$\underline{\operatorname{srank}}_{\mathrm{in}}(T) \le (18 + 3 \cdot 6)\,M_{\mathrm{ns}} = 36\,M_{\mathrm{ns}}. \qquad \square$$

---

## 3. Verification & Epistemic Ledger

- **Lean 4.36.0 Formalization:** [`lean/NonscalarVerifyRank.lean`](lean/NonscalarVerifyRank.lean) — zero external imports, compiled with `-DwarningAsError=true` (**EXIT 0, 12/12 theorems, `0 errors`, `0 warnings`, `0 sorry`, `0 Classical.choice`**; axioms at most `[propext, Quot.sound]`, with 0 axioms on `trilinear_faa_di_bruno_budget`).
- **Exact Zero-Float Python Verifier:** [`src/verify_nonscalar_verify.py`](src/verify_nonscalar_verify.py) & [`certs/nonscalar_verify_certs.json`](certs/nonscalar_verify_certs.json) — **2/2 SHA-256 certificates `ALL PASS`** (`CERT-1` exact $\mathbb{Q}$-AD engine recovering $U \cdot V$ on rational-division scalar product and Strassen $2\times 2$ with 8 zero-tests at exact count $6 M_{\mathrm{ns}} = 42$ vs Chen's $1230$; `CERT-2` exact $\mathcal{R}_3$ quotient identity, trilinear Faà di Bruno recovery of $U V W$, and exact $k=2,3,4$ subset-sum polarization).
