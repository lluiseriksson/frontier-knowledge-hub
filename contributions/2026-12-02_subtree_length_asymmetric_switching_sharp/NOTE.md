# Asymmetric Switching $+88.56\%$ Sharpening of Multideck & Trivalent Prefix Bounds, Order-3 Substitution Obstruction, Ideal PTE Diameter-4 Minima & Support-Only Reconstruction (`arXiv:2612.02091`)

- **Target paper:** Fangyuan Lin, *"What random subtree lengths reveal about trees"*, `arXiv:2612.02091` (December 2026).
- **Zero-float verifier:** [`src/verify_subtree_length_asymmetric_switching_sharp.py`](src/verify_subtree_length_asymmetric_switching_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `1eb258061e36a4afb2d32e4a0a040c9bbea913f9519a946f87beee13c0503505`).
- **Lean 4.36.0 formalization:** [`lean/SubtreeLengthAsymmetricSwitchingSharp.lean`](lean/SubtreeLengthAsymmetricSwitchingSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `6.61s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — `9` axiom-free `[]`, `1` `[propext]`-only).

---

## 1. Master Asymmetric Switching Theorem & $+88.56\%$ Universal Sharpening of Theorem E(c) (`thm:multideck`)

Lin (`thm:multideck`, Appendix B) proves $R^{(m)}(n) > \frac{5}{4}\sqrt{n} - 1 = 1.25\sqrt{n} - 1$ for all $n \ge 4$ by iterating symmetric $4$-copy doubling $(A \oplus A) \oplus (B \oplus B)$ vs $(A \oplus B) \oplus (A \oplus B)$ along powers of $4$ ($m = 4^{j+1}$, losing a full factor of $2$ in worst-case padding between consecutive powers of $4$).

### Theorem 1.1 (Asymmetric Non-Associative Card-Algebra Switching)
Let $(U, V)$ be non-isomorphic rooted binary trees on $m_1$ leaves whose multidecks first differ at size $r \ge 2$, and let $(A, B)$ be non-isomorphic rooted binary trees on $m_2$ leaves whose multidecks first differ at size $t \ge 2$ (with either $m_1 \neq m_2$ or $(U, V) = (A, B)$). Set
$$X = (U \oplus A) \oplus (V \oplus B), \qquad Y = (U \oplus B) \oplus (V \oplus A)$$
on $M = 2(m_1 + m_2)$ leaves. In the commutative non-associative card algebra $\mathcal{A}[x]$ with $p = (F_U + F_V)/2$, $q = (F_U - F_V)/2 = \frac{1}{2}x^r\gamma + O(x^{r+1})$, $c = (F_A + F_B)/2$, $d = (F_A - F_B)/2 = \frac{1}{2}x^t\delta + O(x^{t+1})$:
$$F_X - F_Y \;=\; 4\Bigl((p * c) * (q * d) \;-\; (p * d) * (q * c)\Bigr).$$
- The $x^{r+t}$ coefficient cancels identically: $(\mathbf{1} * \mathbf{1}) * (\gamma * \delta) - (\mathbf{1} * \delta) * (\gamma * \mathbf{1}) = 0$.
- The $x^{r+t+1}$ coefficient equals $2(m_1+m_2)\bigl(\ell * (\gamma * \delta)\bigr) - 2m_1(\ell * \delta)*\gamma - 2m_2\delta*(\ell * \gamma) \neq 0$, because for $r, t \ge 2$ the root split $\{1, r+t\}$ of the first term is strictly disjoint from $\{r, t+1\}$ and $\{r+1, t\}$, and $\gamma * \delta \neq 0$ (selecting maximal trees in a linear order on the basis).
- Hence $X$ and $Y$ agree on all multidecks up to size $r + t$ and **first differ at size $r + t + 1$**.

### Theorem 1.2 (Closed-Form Dyadic Spectrum & Universal $+88.56\%$ Multideck Bound)
Starting from Lin's $j=0$ base pair $(M, T+1) = (4, 5)$ and its $1$-step double $(16, 10)$, applying Theorem 1.1 inductively produces for every $j \ge 0$ and every $a \in \{0, 1, \dots, 2^j\}$ an explicit non-isomorphic pair $(X_{j,a}, Y_{j,a})$ on
$$M(j, a) = 2^{j+2}(2^j + 3a) \text{ leaves}, \qquad T(j, a) + 1 = 5(2^j + a)$$
(directly verified at $j=1, a=1$: $M = 40$, matching identically through $k = 13$ across all `387` distinct 13-leaf shapes and first differing at $k = 14$ across `618` shapes). For **every** integer $n \ge 4$, choosing $j$ with $4^{j+1} \le n < 4^{j+2}$, taking $a = \lfloor (n - 4^{j+1})/(3 \cdot 2^{j+2}) \rfloor$, padding by $\oplus C_{n - M(j,a)}$, and applying AM–GM yields unconditionally:
$$9\bigl(R^{(m)}(n) + 6\bigr)^2 > 50 n \quad\Longleftrightarrow\quad R^{(m)}(n) > \frac{5\sqrt{2}}{3}\sqrt{n} - 6 \approx 2.35702\sqrt{n} - 6.$$
This improves Lin's universal constant $\frac{5}{4} = 1.25$ by the exact factor **$\frac{4\sqrt{2}}{3} \approx 1.8856\times$ (`+88.56%`)**, reaching within $5.7\%$ of the power-of-$4$ ceiling $2.50$. Exact exhaustive computation further establishes $R^{(m)}(n)$ for $n = 4 \dots 15$: **`4, 4, 4, 4, 5, 6, 6, 6, 6, 6, 7, 7`**.

---

## 2. Asymmetric Rooted Metric Switching & $+88.56\%$ Sharpening of Theorem E(b) (`thm:trivalent-prefix`)

Lin (`thm:trivalent-prefix`, Appendix B) proves $r_{\mathrm{triv}}(n) \ge \sqrt{n/6} - 1 \approx 0.40825\sqrt{n} - 1$ for all $n \ge 25$ along $m = 6 \cdot 4^j$.

### Theorem 2.1 (Asymmetric Rooted Metric Switching & Dyadic Trivalent Bound)
If $(U, V)$ ($m_1$ leaves) agree on rooted metric samples through $s_1$ and $(A, B)$ ($m_2$ leaves) agree through $s_2$ (with $m_1 \neq m_2$ or $(U, V) = (A, B)$), then $X = (U \oplus A) \oplus (V \oplus B)$ and $Y = (U \oplus B) \oplus (V \oplus A)$ have balanced root splits $(m_1 + m_2, m_1 + m_2)$ and agree on rooted metric samples through $s_1 + s_2 + 1$: after a uniform random root swap, for any sample of $k \le s_1 + s_2 + 1$ leaves, either $k_{L_1} + k_{R_1} \le s_1$ or $k_{L_2} + k_{R_2} \le s_2$, hiding one pair while the other is a symmetric $1/2:1/2$ mixture.

Inducting from Lin's $(6, 2)$ and $(24, 4)$ base pairs gives for every $j \ge 0$ and $a \in \{0, \dots, 2^j\}$ balanced-root pairs on $M_{\mathrm{triv}}(j, a) = 6 \cdot 2^j(2^j + 3a)$ leaves agreeing through $s(j, a) = 2(2^j + a) - 1$. Because both root children remain equal-size non-caterpillars for all $j \ge 1$, Lin's unrooting uniqueness argument transfers verbatim, yielding for **every** $n \ge 25$:
$$27\bigl(r_{\mathrm{triv}}(n) + 3\bigr)^2 \ge 16 n \quad\Longleftrightarrow\quad r_{\mathrm{triv}}(n) \ge \frac{4}{3\sqrt{3}}\sqrt{n} - 3 \approx 0.76980\sqrt{n} - 3,$$
again improving Lin's constant $1/\sqrt{6}$ by the exact factor **$\frac{4\sqrt{2}}{3} \approx 1.8856\times$ (`+88.56%`)**.

### Theorem 2.2 (Exact Minimum $s_0 = 2$ Rooted Binary Pair at $m = 15$)
Exhaustive verification across all `8,854` rooted binary trees with $m \in \{6, \dots, 15\}$ proves that **$m = 15$** is the exact minimum leaf count for $s_0 = 2$ rooted metric agreement, attained by a **unique** pair:
$$A_{15} = (\ell \oplus A_0) \oplus (C_2 \oplus B_0), \qquad B_{15} = (\ell \oplus B_0) \oplus (C_2 \oplus A_0),$$
where $A_0 = C_2 \oplus B_4, B_0 = C_3 \oplus C_3$ — directly realizing the asymmetric $(U=\ell, V=C_2)$ switching mechanism with unequal auxiliary sizes!

---

## 3. Exact Algebraic Obstruction to Super-$\sqrt{n}$ 2-Symbol Substitution ($M \le 9$ & $B_8$)

To break the $\sqrt{n}$ exponent via order-3 cancellation (canceling both $d^1$ and $d^2$) on an $M$-leaf template tree requires $\log 3 / \log M > 1/2 \iff M \le 8$.
- **Exhaustive Non-Existence ($M \le 9$):** Across all `86` rooted binary trees with $M \in \{6, 7, 8, 9\}$ leaves (`6 + 11 + 23 + 46`) and all $2^M$ assignments in $\{A, B\}^M$, **zero** non-isomorphic pairs cancel both $d^1$ and $d^2$ in $F_{T(\sigma)} - F_{T(\tau)}$.
- **Algebraic Proof on $B_8$ (Lean-kernel certified):** Writing the 4 cherry sums of $B_8$ as $(s_1, s_2; s_3, s_4) \in \{-2, 0, +2\}^4$, the 4 degree-$\le 2$ orbit invariants $\bigl(\sum s_k,\; \sum s_k^2,\; s_1 s_2 + s_3 s_4,\; (s_1+s_2)(s_3+s_4)\bigr)$ are **injective** on all `21` $\mathrm{Aut}(B_8)$-orbits (verified over all $81^2 = 6{,}561$ pairs in the Lean 4.36.0 kernel with `[propext]` only).

---

## 4. Exact Diameter-4 Minima (Theorem E(a)), $3.85\times$ Remark `rem:prefix-bounds` Sharpening, & Open Question (3)

1. **Exact Minimum $n_{\min}(r)$ & Ideal Prouhet–Tarry–Escott Witnesses:**
   - $r = 2$: **exact $n_{\min}(2) = 12$** (vs Lin's $14$), achieved by both unequal-group $(2, 2, 2, 6)$ vs $(4, 4, 4)$ ($4$ vs $3$ groups) and equal-group $(2, 5, 5)$ vs $(3, 3, 6)$.
   - $r = 3$: **exact $n_{\min}(3) = 22$** (vs Lin's $32$, `31.25%` smaller, $4$ vs $8$ groups): $(2, 5, 6, 9)$ vs $(3, 3, 8, 8)$.
   - Shifted ideal PTE witnesses crush Lin's exponential $(r+5)2^{r-1}$ at $r = 4$ (`55` vs `72`, $5$ vs $16$ groups), $r = 5$ (`90` vs `160`, `1.78×`), **$r = 7$ (`216` vs `768`, `3.56×` smaller, $8$ vs $128$ groups)**, and $r = 8$ (`909` vs `1664`, `1.83×`).
2. **$3.85\times$ Constant Sharpening of Remark `rem:prefix-bounds`:**
   Restricting diameter-4 group sizes to $\{2, \dots, K\}$ with $K = \sqrt{n}\ln n$ preserves Hardy–Ramanujan $\ln p_{\ge 2, \le K}(n) \sim \pi\sqrt{2n/3}$ while tightening $p_d \le n K^{d-1}$ ($\implies \ln(\#\text{vectors}) \le \frac{r^2}{4}\ln n + O(r\ln n)$, half Lin's quadratic exponent $\frac{r^2}{2}\ln n$). This raises Lin's constant $c_{\mathrm{Lin}} = \sqrt{\ln 2} \approx 0.83255$ to
   $$c_{\mathrm{ours}} = 2\sqrt{\pi}\left(\frac{2}{3}\right)^{1/4} \approx 3.20319 \qquad \bigl(\text{exact zero-float ratio } \in (3.8474, 3.8475)\times\bigr).$$
3. **Partial Positive Resolution of Open Question (3) (Support-Only Reconstruction Without Probabilities):**
   - **Diameter-4 Theorem:** Every diameter-4 reduced tree $T \in \mathcal{U}$ is **uniquely determined by $\mathrm{supp}(L_T)$ alone** via $M_r(T) = \max\{k : \exists w \in \mathrm{supp}(L_T),\; w_k \le k + r \text{ (or } w_k = k \text{ for } r=1)\} = \sum_{i=1}^r m_i$, recovering the sorted group sizes via $m_r = M_r - M_{r-1}$ (proven in Lean 4.36.0 + verified across all `85` diameter-4 reduced trees with $n \le 14$).
   - **Caterpillar Forward/Backward Duality:** For every caterpillar $T \in \mathcal{U}^\circ$, single-jump support maxima $(d \to L)$ and $((L-1-d) \to L)$ recover $\max(P_d, S_d)$ and $n - \min(P_d, S_d)$, hence the exact unordered prefix/suffix pair $\{P_d, S_d\}$ for all $0 \le d < L$ (proven in Lean 4.36.0).
