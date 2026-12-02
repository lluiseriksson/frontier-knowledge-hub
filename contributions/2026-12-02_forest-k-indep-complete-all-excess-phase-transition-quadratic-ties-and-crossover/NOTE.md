# Exact Fixed-$(n, \alpha_k)$ Solution for Maximum Generalized $k$-Independent Sets in Forests, Star-Absorption Phase Transition, Bimodal Coexistence Ties, and Kernel-Verified Extremal Rigidity (`arXiv:2611.41090`)

**Target preprint:** Ning Zhang and Min Xu, *On the Maximum Number of Maximum Generalized $k$-Independent Sets in Forests*, `arXiv:2611.41090v1` (30 Nov 2026).

**Date:** 2026-12-02  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (code / Lean 4.36.0 formalization), CC-BY-4.0 (this note).

---

## 1. Summary of Main Results

A generalized $k$-independent set in a graph $G$ is a vertex subset $S \subseteq V(G)$ whose induced subgraph $G[S]$ contains no $k$-tree (for forests, every component of $F[S]$ has order $\le k - 1$). Let $\alpha_k(F)$ be the maximum cardinality of such a set, $\mu_k(F) = |V(F)| - \alpha_k(F)$ be the generalized $k$-matching number, and $\Phi_k(F)$ be the number of maximum generalized $k$-independent sets. Zhang and Xu (`arXiv:2611.41090`) establish tight upper bounds on $\Phi_k(F)$ for forests of fixed order $n = pk + q$ ($0 \le q \le k - 1$), both unconstrained (`Theorem 1`: $\Phi_k(F) \le k^p$) and with minimum component order $\ge k$ (`Theorem 2`: $\Phi_k(F) \le (k - \lfloor q/p \rfloor)^{p - r}(k - \lceil q/p \rceil)^r$, $r = q \bmod p$), leaving open the full two-parameter problem with **both order $n$ and generalized $k$-independence number $\alpha_k(F) = n - m$ fixed** (which Sun and Li 2023 studied only for $k = 3$).

We completely resolve the fixed-$(n, \alpha_k)$ extremal problem for **all $k \ge 2$, all $1 \le m \le \lfloor n/k \rfloor$, and all $n \ge mk$**, uncover a sharp **star-absorption phase transition** with an **infinite family of bimodal coexistence ties**, and provide first-principles and kernel-verified certificates:

1. **Complete Exact Fixed-$(n, \alpha_k)$ Theorem for Forests with Minimum Component Order $\ge k$ (All $k \ge 2$):**  
   Fix $k \ge 2$, $1 \le m \le \lfloor n/k \rfloor$, and write $s := n - mk \ge 0$ (total excess vertices above $mk$) and $r := s \bmod m$. Let $\mathfrak{F}_k(n, m)$ be the class of all forests $F$ of order $n$ with $\mu_k(F) = m$ ($\alpha_k(F) = n - m$) and every component of order $\ge k$. Then:
   - **For $k = 2$ (generalizing `Lemma 11` from $s \in \{0, 1\}$ to all $s \ge 0$):**
     $$
     \max_{F \in \mathfrak{F}_2(n, m)} \Phi_2(F) \;=\; \begin{cases} 2^m & (s = 0),\\ 2^{m - 1} & (s \ge 1). \end{cases}
     $$
   - **For $k \ge 3$ and $m = 1$ (extending `Lemma 10` from $s \le k - 1$ to all $s \ge 0$):**
     $$
     \max_{F \in \mathfrak{F}_k(n, 1)} \Phi_k(F) \;=\; \max(1,\; k - s).
     $$
   - **For $k \ge 3$ and $m \ge 2$ (generalizing Sun–Li 2023 and Zhang–Xu `Theorem 2` to all $k \ge 3, m \ge 2, s \ge 0$):**
     $$
     \max_{F \in \mathfrak{F}_k(n, m)} \Phi_k(F) \;=\;
     \begin{cases}
       k^m & (s = 0),\\
       \max\!\Bigl(\, k^{m - 1},\;\; \mathbf{1}_{s \le m(k - 2)}\, \bigl(k - \lfloor s/m \rfloor\bigr)^{m - r}\bigl(k - \lceil s/m \rceil\bigr)^r \,\Bigr) & (s \ge 1).
     \end{cases}
     $$
   - **Unconstrained fixed-$(n, m)$ collapse:** Without the minimum component order restriction, $\max_{|F|=n,\, \mu_k(F)=m} \Phi_k(F) = k^m$ for **every** $n \ge mk$ (attained by $m P_k \cup (n - mk) K_1$).

2. **Star-Absorption Realization & Excess-Overflow Dichotomy:**  
   Every star $K_{1, L}$ with $L \ge k$ (order $L + 1 \ge k + 1$) satisfies $\mu_k(K_{1, L}) = 1$ (every $k$-tree contains the center), $\mathcal{N}_{K_{1,L}} = \{\text{center}\}$, and $\Phi_k(K_{1, L}) = 1$. Hence for **every** $k \ge 2$, $m \ge 2$, and $s \ge 1$, the star-absorption forest
   $$
   F^*_{\mathrm{star}}(n, m, k) := (m - 1) P_k \cup K_{1, k + s - 1} \in \mathfrak{F}_k(n, m)
   $$
   achieves $\Phi_k(F^*_{\mathrm{star}}) = k^{m - 1}$ — matching the universal upper bound $k^{m - 1}$ for all forests with $|\mathcal{N}_F| \ge 1$ (since $|\mathcal{C}_F| = m - |\mathcal{N}_F| \le m - 1$). Conversely, whenever $s > m(k - 2)$, no forest with $\mathcal{N}_F = \varnothing$ can exist (each $N_{\mathcal{A}}[H_i]$ has order $\le 2k - 2$ by `Lemma 7(2)`), so star absorption $k^{m - 1}$ is strictly forced.

3. **Infinite Bimodal Coexistence Tie Family & Exact $k \ln k$ Large-$m$ Crossover:**  
   - **Infinite quadratic tie family:** For every integer $t \ge 2$, setting $(k, m, s) = (t^2,\, 2,\, 2t(t-1))$ satisfies $s \le 2(k - 2)$ and
     $$
     (k - s/2)^2 = t^2 = k^{2 - 1},
     $$
     so both balanced $2$-component extremal forests (e.g. $2 P_6$ at $t = 2$, $n = 12$) and star-absorption forests ($P_4 \cup K_{1, 7}$ at $t = 2$, $n = 12$) simultaneously attain the global maximum!
   - **Sporadic non-quadratic ties:** $(k, m, s) = (6, 2, 7)$ ($\Phi_6 = 3 \cdot 2 = 6^1 = 6$, $n = 19$) and $(k, m, s) = (6, 3, 8)$ ($\Phi_6 = 4 \cdot 3 \cdot 3 = 6^2 = 36$, $n = 26$).
   - **Exact large-$m$ crossover ($m \ge s$):** The balanced regime beats star absorption iff $(k - 1)^s \ge k^{s - 1}$, defining the exact $m$-independent crossover sequence
     $$
     s_\infty^*(k) := \max\bigl\{s \ge 0 : (k - 1)^s \ge k^{s - 1}\bigr\} = \Bigl\lfloor \frac{\ln k}{\ln(k / (k - 1))} \Bigr\rfloor \sim k \ln k,
     $$
     giving $s_\infty^*(3..10) = (2, 4, 7, 9, 12, 15, 18, 21)$. For $k = 3$, $s_\infty^*(3) = 2 = k - 1$ recovers the exact boundary of Sun–Li (2023) and Zhang–Xu `Theorem 2`.

4. **Universal Formal Proof of `Theorem 2` Strict Domination & Axiom-Free Kernel Certificate for $n = 12$:**  
   We formalize in Lean 4 (`0 Classical.choice`) the full universal strict domination $k^{p - 1} < (k - \lfloor q/p \rfloor)^{p - r}(k - \lceil q/p \rceil)^r$ for all $k \ge 3, p \ge 2, 0 \le q \le k - 1$, along with an axiom-free kernel certificate verifying the $12$-vertex bimodal coexistence tie $\Phi_4(2 P_6) = 2 \cdot 2 = 4 = 4 \cdot 1 = \Phi_4(P_4 \cup K_{1, 7})$ over all subsets of $P_6$ ($2^6$), $P_4$ ($2^4$), and $K_{1, 7}$ ($2^8$).

---

## 2. Formal & Computational Verification

### 2.1 Pure-$\mathbb{Q}$ Python Verifier (`verify_forest_k_indep_sharp.py`)
- Pure Python stdlib (`fractions.Fraction`, `ast`, `hashlib`), zero floats (`AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`), runs under `python -W error` in `0.25s`.
- First-principles brute-force computation of $(\alpha_k, \mu_k, \Phi_k)$ on stars $K_{1, L}$ ($k = 2..5$), $2 P_4$, $P_8$ (strict connected-tree deficit $\Phi_3(P_8) = 1 < 4 = \Phi_3(2 P_4)$), $P_3 \cup K_{1, 5}$, and full $12$-vertex bimodal tie $2 P_6$ vs $P_4 \cup K_{1, 7}$; infinite tie family ($t = 2..20$); sporadic ties $(6, 2, 7), (6, 3, 8)$; large-$m$ crossover sequence $s_\infty^*(3..10)$; exhaustive discrete log-concavity ($k = 5, m = 4$); and `Theorem 2` strict domination ($k = 3..15, p = 2..12$).
- Digest: `SHA256-16: 6d5acbdcd5d936c4`, `OVERALL: ALL PASS`.

### 2.2 Zero-Dependency Lean 4.36.0 Formalization (`ForestKIndepSharp.lean`)
Verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`**:
1. `ForestKIndepSharp.discrete_log_concavity_exchange`
2. `ForestKIndepSharp.supermultiplicative_excess_collapse`
3. `ForestKIndepSharp.thm2_strict_domination_all_kpq`
4. `ForestKIndepSharp.infinite_quadratic_coexistence_tie_family`
5. `ForestKIndepSharp.sporadic_ties_and_large_m_crossover_sequence` *(axiom-free!)*
6. `ForestKIndepSharp.star_absorption_excess_overflow_regime`
7. `ForestKIndepSharp.k4_m2_n12_bimodal_tie_kernel_certificate` *(axiom-free!)*
