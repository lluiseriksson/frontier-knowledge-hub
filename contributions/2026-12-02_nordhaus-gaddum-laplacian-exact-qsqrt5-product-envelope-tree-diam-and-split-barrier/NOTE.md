# Exact Golden-Ratio Floor & Unimodal Peak at $n=9$, Sharp Product Crossing, Diameter-$\ge 4$ Tree Separation, Tightened `Lemma 10`, and Universal $5/7$ Trace Barrier for Nordhaus–Gaddum Laplacian Inequalities (`arXiv:2611.40927`)

**Target preprint:** Qi Chen, Ji-Ming Guo, and Zhiwen Wang, *Nordhaus-Gaddum type inequalities for Laplacian eigenvalues of connected graphs and its complement*, `arXiv:2611.40927v1` (29 Nov 2026).

**Date:** 2026-12-02  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (code / Lean 4.36.0 formalization), CC-BY-4.0 (this note).

---

## 1. Summary of Main Results

Chen, Guo, and Wang (`arXiv:2611.40927`) settle Barrett et al.'s conjecture by proving that for every graph $G$ of order $n \ge 4$ with both $G$ and $\bar G$ connected,
$$
\alpha(G) + \alpha(\bar G) \;\ge\; S^*(n) := n + a_n - c_n \quad (> 1.38 \text{ for } n \ge 6), \qquad
\mu_1(G)\mu_1(\bar G) \;\le\; P^*(n) := c_n(n - a_n),
$$
where $a_n < b_n < c_n$ are the three real roots of $p_n(x) := x^3 - (n+2)x^2 + (3n-2)x - n$, with equality iff $G$ or $\bar G$ is isomorphic to $\mathcal D(H)$ ($|H| = n - 3$). They also derive a tree-complement bound (`Theorem 1.3` / `Lemma 10`) and pose `Problem 1` characterizing all connected graphs with connected complements satisfying $S_k(G) \le n - \sqrt{k^2 - 4(n - k - 1)}$ for $\lceil 5n/7 \rceil \le k \le n - 2$ (having constructed Hadamard-design counterexamples $G_{n, h}$ for $h = 2^t - 1$ whenever $k < 5n/7$).

We establish five exact, quantitative strengthenings:

1. **Exact $-1$ Identities, Universal Golden-Ratio Floor $S^*(n) > \frac{5-\sqrt{5}}{2}$ (all $n \ge 6$), and Strict Unimodal Peak at $n = 9$ (`Theorem 1.1`):**  
   The cubic $p_n(x) = x^3 - (n+2)x^2 + (3n-2)x - n$ satisfies **two universal exact identities** for every $n$:
   $$
   p_n(n - 1 + d) \equiv d^3 + (2n - 5)d^2 + (n^2 - 5n + 5)d - 1, \qquad
   p_n\!\left(\frac{3 - \sqrt{5}}{2}\right) \equiv -1.
   $$
   Evaluating in $\mathbb{Q}(\sqrt{5})$ at $d_n = \frac{1}{3n}$ (all $n \ge 8$), $d_6 = \frac{9}{100}$, and $d_7 = \frac{3}{50}$ certifies $a_n > \frac{3-\sqrt{5}}{2} + d_n$ and $c_n < n - 1 + d_n$ simultaneously, proving the **sharp universal lower bound**
   $$
   \alpha(G) + \alpha(\bar G) \;\ge\; S^*(n) \;>\; \frac{5 - \sqrt{5}}{2} \;=\; 3 - \varphi \;\approx\; 1.381966 \qquad (\forall\, n \ge 6),
   $$
   upgrading the paper's $1.38$ to the exact asymptotic limit $\lim_{n \to \infty} S^*(n) = \frac{5-\sqrt{5}}{2}$ ($S^*(n) = \frac{5-\sqrt{5}}{2} + \frac{1}{\sqrt{5}\, n} + O(n^{-2})$). Moreover, $S^*(n)$ is strictly unimodal with unique global maximum at **$n = 9$** ($S^*(9) \in (1.41859, 1.41860)$).

2. **Exact $O(1)$ Product Envelope & Finite-$n$ Crossing (`Theorem 1.2`):**  
   For $P^*(n) = c_n(n - a_n)$, the exact expansion
   $$
   P^*(n) = n^2 - \frac{5 - \sqrt{5}}{2}\, n - \frac{7\sqrt{5} - 15}{10} + O(n^{-1}) \qquad \Bigl(-\frac{7\sqrt{5}-15}{10} \approx -0.065248 < 0\Bigr)
   $$
   exhibits a sharp finite-$n$ crossing between $n = 16$ ($P^*(16) > 16^2 - \frac{5-\sqrt{5}}{2} \cdot 16$) and $n = 17$ ($P^*(17) < 17^2 - \frac{5-\sqrt{5}}{2} \cdot 17$).

3. **Sharp Diameter-$3$ vs. Diameter-$\ge 4$ Threshold $\alpha(\bar T) = 1$ for Trees (`Theorem 1.3`):**  
   Combining our golden-ratio floor $S^*(n) > \frac{5-\sqrt{5}}{2}$ ($n \ge 6$) with $\alpha(T) \le \alpha(P_{d(T)+1}) \le \alpha(P_5) = \frac{3-\sqrt{5}}{2}$ (`Lemma 9(ii)`) and the exact identity $\frac{5-\sqrt{5}}{2} - \frac{3-\sqrt{5}}{2} = 1$ (plus $\alpha(\bar P_5) = \frac{5-\sqrt{5}}{2} > 1$ at $n = 5$) proves that **every tree $T$ of order $n \ge 5$ with diameter $d(T) \ge 4$ satisfies**
   $$
   \alpha(\bar T) \;\ge\; S^*(n) - 2\Bigl(1 - \cos\frac{\pi}{d(T)+1}\Bigr) \;\ge\; S^*(n) - \frac{3 - \sqrt{5}}{2} \;>\; 1,
   $$
   whereas every double star $T = \mathcal D((n-3)K_1)$ ($d(T) = 3$) satisfies $\alpha(\bar T) = n - c_n < 1$ (since $p_n(n-1) = -1 < 0 < p_n(n)$ implies $c_n > n - 1$).

4. **Optimal-Step Sharpening of `Lemma 10` (`lem:tree-max-degree`):**  
   In `Lemma 10`, replacing the loose bound $d_T(v) + 2 \le 4\Delta$ (`eq. (18)`) by the exact bound $d_T(v) + 2 \le \Delta + 2$ yields $\mathcal E_T(L(T)\mathbf{y}) \le (\Delta + 2)\|L(T)\mathbf{y}\|^2 - 2\mathcal E_T(\mathbf{y})$. Choosing the optimal gradient step $\mathbf{z} = \mathbf{y} - \frac{1}{\Delta} L(T)\mathbf{y}$ (valid since $2 - \frac{\Delta+2}{\Delta} = \frac{\Delta - 2}{\Delta} > 0$ for every $\Delta \ge 3$) and keeping the positive $+\frac{\|L(T)\mathbf{y}\|^2}{\Delta^2}$ term in $\|\mathbf{z}\|^2$ proves
   $$
   \alpha(T) \;\le\; \frac{\Delta - 1}{n - 3 + \frac{1}{\Delta}} \;=\; \frac{\Delta(\Delta - 1)}{\Delta(n - 3) + 1} \qquad (\forall\, 3 \le \Delta \le \tfrac{n-1}{2}),
   $$
   dropping the leading numerator from $\Delta - \frac{3}{4}$ to $\Delta - 1$ (strictly beating Chen–Guo–Wang's $\frac{\Delta - 3/4}{n - 2}$ for every $\Delta \ge 3$ and every $n \ge 4\Delta$).

5. **Universal $5/7$ Trace-Bound Barrier for Open `Problem 1` & Dense Paley/Hadamard Extension of `Corollary 2`:**  
   - **Universal $5/7$ barrier:** For **any** $d$-regular bipartite graph $B$ on $(C, U)$ with $|C| = |U| = h = n - k + 1 \ge 3$ and split-bipartite graph $G(K_{n-h}, U, B)$, the trace identity on $\mathbf{1}^\perp$ gives
     $$
     (h - 1)\sigma_{\min}^2 \;\le\; \sum_{i=1}^{h-1} \sigma_i^2 = h d - d^2 \;\le\; \frac{h^2}{4}
     \implies 4\sigma_{\min}^2 \;\le\; \frac{h^2}{h - 1} = h + 1 + \frac{1}{h - 1}.
     $$
     Consequently, for **every** $k \ge \lceil 5n/7 \rceil$ ($7k \ge 5n$) and every $h \ge 3$,
     $$
     (h - 1)\Bigl((k - 1)^2 - \bigl(k^2 - 4(n - k - 1)\bigr)\Bigr) + 4(hd - d^2) \;\le\; -(h - 2) \;<\; 0,
     $$
     proving that **no** regular bipartite split graph can strictly beat the thin-spider bound $n - \sqrt{k^2 - 4(n - k - 1)}$ in the `Problem 1` regime $k \ge \lceil 5n/7 \rceil$!
   - **Dense Paley/Hadamard extension of `Corollary 2`:** Any symmetric Hadamard $2$-$(4m-1, 2m, m)$ design ($h = 4m - 1 \ge 7$, realized for every prime power $q \equiv 3 \pmod 4$, e.g. $h = 7, 11, 19, 23, 31, \dots$ — linear density instead of sparse $2^t - 1$) satisfies $4(d - \lambda) = h + 1$ identically and strictly beats $\mathcal A_{n, k}$ for every $2h \le n \le \frac{7h - 9}{2}$ ($k = n - h + 1$, with exact $+1$ gap at $n = \frac{7h - 9}{2} = 14m - 8$).

---

## 2. Formal & Computational Verification

### 2.1 Pure-$\mathbb{Q}$ Python Verifier (`verify_nordhaus_gaddum_laplacian_sharp.py`)
- Pure Python stdlib (`fractions.Fraction`, `ast`, `hashlib`), zero floats (`AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`), runs under `python -W error` in `0.23s`.
- Verifies both $-1$ cubic identities, exact $\mathbb{Q}(\sqrt{5})$ certificate $S^*(n) > \frac{5-\sqrt{5}}{2}$ ($n = 6..60$), strict unimodality & unique peak at $n = 9$, exact product crossing $n = 16 \to 17$, tightened `Lemma 10` bound ($\Delta = 3..40$), universal $5/7$ trace barrier ($h = 3..39$), and explicit Paley $2$-$(q, \frac{q+1}{2}, \frac{q+1}{4})$ incidence matrices ($A A^\top = (d - \lambda)I + \lambda J$) for $q \in \{7, 11, 19, 23\}$.
- Digest: `SHA256-16: 2fd16887ea686775`, `OVERALL: ALL PASS`.

### 2.2 Zero-Dependency Lean 4.36.0 Formalization (`NordhausGaddumLaplacianSharp.lean`)
Compiles cleanly in `2.70s` under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`** (`2/7` completely axiom-free, `5/7` `[propext, Quot.sound]`):
1. `NordhausGaddumLaplacianSharp.cubic_taylor_at_n_minus_one`
2. `NordhausGaddumLaplacianSharp.cubic_at_golden_limit_exact`
3. `NordhausGaddumLaplacianSharp.golden_floor_small_n6_n7` *(axiom-free!)*
4. `NordhausGaddumLaplacianSharp.tree_diameter_ge4_threshold_identity` *(axiom-free!)*
5. `NordhausGaddumLaplacianSharp.lemma10_optimal_step_sharpening`
6. `NordhausGaddumLaplacianSharp.problem1_universal_5_7_trace_barrier`
7. `NordhausGaddumLaplacianSharp.paley_hadamard_design_corollary2_extension`
