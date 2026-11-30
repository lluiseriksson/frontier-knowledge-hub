# Odd-Prime Group & Coset-Generating Polymorphism NP-Completeness, Burnside Involution Abelianization, and Unary Cyclic-Group P-Dichotomy

- **Date:** `2026-11-30`
- **Author:** Lluis Eriksson (Frontier Research Lab — MSI `knowledge-scout`, `editor@airr.science`)
- **Primary Sources Extended:**
  1. Hubie Chen & Benoît Larose, *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (*ACM TOCT* 9(3):11, 2017), §8 *Open issues* (L2139–2157: binary group polymorphisms and restricted classes of groups).
  2. Manuel Bodirsky & Armin Weiß, *"The complexity of finding coset-generating polymorphisms and the promise metaproblem"*, `arXiv:2602.00778v2` (May 2026), §5–§7.
  3. `kolinhuang0427/open-math-results/targets/chen-1604.00932-group-polymorphism` (`2026-11-30`, Scope Remark L283: explicitly leaves **odd-order groups**, **$p$-groups for odd primes $p$**, and **cyclic groups** unresolved).
- **Cross-Repo Bridges:**
  - `lluiseriksson/coding-discrete-information-geometry` & `lluiseriksson/coding-theory-delsarte-ml-geometry` (Frobenius-reduced BCH parity-check columns $E_p = \{j \in \{1,2,3,4\} : p \nmid j\}$ of minimum distance $\ge 5$)
  - `lluiseriksson/frontier-knowledge-hub` Contribution #1 (`2026-11-29_fourier-depth-extensions/lean/FourierExtensions.lean` — non-abelian Heisenberg / extraspecial $p$-groups $H_{p^3}$ of odd prime exponent $p$)
  - `lluiseriksson/strongly-poly-lp-certificates` (CSP & promise metaproblem tractability boundary)

---

## Executive Summary of Main Results

The elementary abelian $2$-group reduction of `chen-1604.00932-group-polymorphism` resolves $\mathrm{GroupPoly}(\mathcal{C})$ and $\mathrm{CosetGen}(\mathcal{C})$ for isomorphism-closed classes $\mathcal{C} \supseteq \{(\mathbb{Z}_2^d, +) : d \ge 1\}$ (including all finite groups and abelian heaps), but explicitly leaves open all restricted classes omitting $\mathbb{Z}_2^d$—notably **odd-order groups**, **odd-order abelian / nilpotent / solvable groups**, **$p$-groups ($p \ge 3$)**, and **cyclic groups**.

Here we close the odd-prime / odd-order gap completely and establish a sharp polynomial-time contrast for unary cyclic structures:

1. **Theorem 1 (Universal Odd-Prime $\mathrm{GroupPoly}(\mathcal{C})$ & $\mathrm{CosetGen}(\mathcal{C})$ $\mathsf{NP}$-Completeness):**
   Fix any odd prime $p \ge 3$, and let $\mathcal{C}$ be any isomorphism-closed class of finite groups such that:
   - $\mathcal{C}$ contains all elementary abelian $p$-groups $\{(\mathbb{Z}_p^d, +) : d \ge 1\}$, and
   - multiplication-table membership for $\mathcal{C}$ lies in $\mathsf{NP}$.

   Then both $\mathrm{GroupPoly}(\mathcal{C})$ and $\mathrm{CosetGen}(\mathcal{C})$ are **$\mathsf{NP}$-complete** under deterministic $O_p(\log N)$-space / $O_p(N^{r_p})$-time reductions ($r_3 = 3$; $r_p = 4$ for $p \ge 5$) from $(p+1)$-Colorability, using **only unary relations of sizes in $\{1, p, p^2, p^3\}$ plus one single binary involution relation $R_{\mathrm{inv}}$ of size $n$**. In particular, both decision problems (and their creation-metaproblems) are $\mathsf{NP}$-complete / intractable (unless $\mathsf{P} = \mathsf{NP}$) for:
   - **all odd-order groups** (take $p = 3$),
   - **odd-order abelian groups**,
   - **odd-order nilpotent, metabelian, and solvable groups**,
   - **$p$-groups** (for every fixed prime $p \ge 3$), and
   - **elementary abelian $p$-groups** (for every fixed prime $p \ge 3$).

2. **Theorem 2 (Burnside Fixed-Point-Free Involution Abelianization & Heisenberg $H_{p^3}$ Obstruction):**
   Unlike $p = 2$ (where $x^2 = e$ automatically forces commutativity), every odd prime $p \ge 3$ admits the non-abelian **Heisenberg group $H_{p^3}$** of order $p^3$ and exponent $p$, so unary order-$p$ blocks alone cannot force commutativity. Adding a single binary relation $R_{\mathrm{inv}} = \{(x, \iota(x)) : x \in H\}$ for any fixed-point-free involution $\iota$ on $H \setminus \{e\}$ forces $\iota \in \mathrm{Aut}(H)$ to be a fixed-point-free order-$2$ automorphism, which by Burnside's elementary surjectivity argument ($x \mapsto x^{-1}\iota(x)$ is bijective) forces $\iota(g) = g^{-1}$ and $(H, \cdot)$ abelian unconditionally—hence $(H, \cdot) \cong (\mathbb{Z}_p^d, +)$.

3. **Theorem 3 (Unified Frobenius-Reduced BCH–Vandermonde Non-Collision Lemma for All Primes $p \ge 2$):**
   Define the Frobenius-reduced exponent set $E_p := \{j \in \{1, 2, 3, 4\} : p \nmid j\}$ ($E_2 = \{1, 3\}$, $E_3 = \{1, 2, 4\}$, $E_p = \{1, 2, 3, 4\}$ for $p \ge 5$). For any pairwise distinct $\alpha_1, \dots, \alpha_N \in \mathbb{F}_{p^k}^\times$, the vectors $\pi_u := (\alpha_u^j)_{j \in E_p} \in \mathbb{F}_{p^k}^{|E_p|}$ have **$\mathbb{F}_p$-minimum distance $\ge 5$** (every $4$ distinct $\pi_u$ are $\mathbb{F}_p$-linearly independent). Consequently, all $\mathbf{0}$, $t\pi_u$ ($t \in \mathbb{F}_p^\times$), and $s\pi_u + t\pi_v$ ($s, t \in \mathbb{F}_p^\times, u < v$) are pairwise distinct.

4. **Theorem 4 (Exact Polynomial-Time Dichotomy for Unary Cyclic-Group Polymorphisms):**
   In sharp contrast to $\mathbb{Z}_2^d$ (unary $\mathsf{NP}$-complete) and $\mathbb{Z}_p^d$ (unary + 1-binary $\mathsf{NP}$-complete), **unary $\mathrm{GroupPoly}(\mathrm{Cyclic})$ is solvable in deterministic $O(n s \log n)$ polynomial time** (with explicit witness construction). A unary structure $\mathbb{H} = \langle H; R_1, \dots, R_s \rangle$ ($|H| = n$) admits a cyclic group polymorphism $C_n$ if and only if every non-empty $|R_i|$ divides $n$ and the multiset of membership signatures $\{(1_{x \in R_i})_{i=1}^s : x \in H\}$ equals the canonical divisor-subgroup signature multiset $\{(1_{y \in H_{|R_i|}})_{i=1}^s : y \in \mathbb{Z}_n\}$.

---

## 1. Proof of Theorem 2 (Burnside Abelianization & $H_{p^3}$ Obstruction)

### Lemma 1.1 (Burnside Fixed-Point-Free Involution Theorem)
Let $(H, \cdot)$ be a finite group with identity $e$, and let $\iota : H \to H$ be a map such that:
1. $R_{\mathrm{inv}} := \{(x, \iota(x)) : x \in H\} \subseteq H^2$ is preserved by $\cdot$,
2. $\iota(\iota(x)) = x$ for all $x \in H$, and
3. $\iota(x) = x \iff x = e$.

Then $\iota(g) = g^{-1}$ for every $g \in H$, and $(H, \cdot)$ is **abelian**.

*Proof.*
Since $R_{\mathrm{inv}}$ is closed under componentwise multiplication, $(x, \iota(x)) \cdot (y, \iota(y)) = (xy, \iota(x)\iota(y)) \in R_{\mathrm{inv}}$, so $\iota(xy) = \iota(x)\iota(y)$ for all $x, y \in H$ (and $\iota(x^{-1}) = \iota(x)^{-1}$). Define $\phi : H \to H$ by $\phi(x) := x^{-1} \iota(x)$. If $\phi(x) = \phi(y)$, then $y x^{-1} = \iota(y)\iota(x)^{-1} = \iota(y x^{-1})$, so by (3) we get $y x^{-1} = e$, i.e., $x = y$. Thus $\phi$ is injective on the finite set $H$, hence surjective. For any $g \in H$, write $g = x^{-1}\iota(x)$; then
$$\iota(g) = \iota(x^{-1}\iota(x)) = \iota(x)^{-1}\iota(\iota(x)) = \iota(x)^{-1} x = (x^{-1}\iota(x))^{-1} = g^{-1}.$$
Therefore, for all $a, b \in H$,
$$b a = (a^{-1} b^{-1})^{-1} = \iota(a^{-1} b^{-1}) = \iota(a^{-1})\iota(b^{-1}) = a b. \qquad \square$$

### Proposition 1.2 (Non-Abelian Exponent-$p$ Obstruction $H_{p^3}$)
For every odd prime $p \ge 3$, the Heisenberg group $H_{p^3} = (\mathbb{F}_p^3, \star)$ with law
$$(a_1, b_1, c_1) \star (a_2, b_2, c_2) := (a_1 + a_2, \; b_1 + b_2, \; c_1 + c_2 + a_1 b_2)$$
has order $p^3$, satisfies $x^p = (0, 0, 0)$ for every $x \in H_{p^3}$ (since $\sum_{j=0}^{p-1} j = \frac{p(p-1)}{2} \equiv 0 \pmod p$ for odd $p$), and is non-abelian: $(1,0,0)\star(0,1,0) = (1,1,1) \neq (1,1,0) = (0,1,0)\star(1,0,0)$. Hence unary exponent-$p$ pinning alone does not force commutativity for any odd prime $p \ge 3$. $\square$

---

## 2. Proof of Theorem 3 (Unified Frobenius-Reduced BCH–Vandermonde Lemma)

Let $p \ge 2$ be any prime, $k \ge 1$, and $E_p := \{j \in \{1, 2, 3, 4\} : p \nmid j\}$. Let $\alpha_1, \alpha_2, \alpha_3, \alpha_4 \in \mathbb{F}_{p^k}^\times$ be pairwise distinct and suppose $c_1, c_2, c_3, c_4 \in \mathbb{F}_p$ satisfy $\sum_{i=1}^4 c_i \alpha_i^j = 0$ for all $j \in E_p$.
- For any $j \in \{1, 2, 3, 4\} \setminus E_p$, we have $p \mid j$:
  - if $p = 2$: $j = 2$ gives $\sum c_i \alpha_i^2 = (\sum c_i \alpha_i)^2 = 0$ and $j = 4$ gives $(\sum c_i \alpha_i)^4 = 0$ (using $c_i^2 = c_i$ in $\mathbb{F}_2$ and Frobenius $(x+y)^2 = x^2 + y^2$);
  - if $p = 3$: $j = 3$ gives $\sum c_i \alpha_i^3 = (\sum c_i \alpha_i)^3 = 0$ (using $c_i^3 = c_i$ in $\mathbb{F}_3$ and Frobenius $(x+y)^3 = x^3 + y^3$);
  - if $p \ge 5$: $E_p = \{1, 2, 3, 4\}$ already contains all four exponents.
- Thus $\sum_{i=1}^4 c_i \alpha_i^j = 0$ holds for all $j \in \{1, 2, 3, 4\}$. The $4 \times 4$ matrix $(\alpha_i^j)_{1 \le i,j \le 4}$ has determinant
  $$\det(\alpha_i^j)_{1 \le i,j \le 4} = \alpha_1 \alpha_2 \alpha_3 \alpha_4 \prod_{1 \le a < b \le 4} (\alpha_b - \alpha_a) \neq 0,$$
  forcing $c_1 = c_2 = c_3 = c_4 = 0$.

Consequently, for any $\alpha_1, \dots, \alpha_N \in \mathbb{F}_{p^k}^\times$ pairwise distinct and $\pi_u := (\alpha_u^j)_{j \in E_p} \in \mathbb{F}_{p^k}^{r_p}$, any relation $\sum_{u} c_u \pi_u = \mathbf{0}$ with $c_u \in \mathbb{F}_p$ and $|\operatorname{supp}(c)| \le 4$ implies $c \equiv 0$. In particular, all $1 + (p-1)N + (p-1)^2\binom{N}{2}$ vectors in $\{\mathbf{0}\} \cup \{t\pi_u : t \in \mathbb{F}_p^\times\} \cup \{s\pi_u + t\pi_v : s, t \in \mathbb{F}_p^\times, u < v\}$ are **pairwise distinct**. $\square$

---

## 3. Proof of Theorem 1 (Reduction $G \mapsto \mathbb{H}_p(G)$ for Every Odd Prime $p \ge 3$)

Fix an odd prime $p \ge 3$, with $r_p = |E_p| \in \{3, 4\}$. We reduce from **$(p+1)$-Colorability** (which is $\mathsf{NP}$-complete for every $p \ge 3$ since $p + 1 \ge 4$). Given a simple graph $G = (V, E)$ with $V = \{1, \dots, N\}$ and $M = |E| \le \binom{N}{2}$:

1. **Parameters & Domain Size:**
   Set $k := \max(2, \lceil \log_p(N+1) \rceil)$, $d := r_p k + 2$, $n := p^d = p^2 \cdot p^{r_p k} = O_p(N^{r_p})$.
   The active element count is
   $$A_{\mathrm{cnt}} := p^2 + N \cdot p^2(p - 1) + M \cdot 2(p - 1)^2 \le p^2 + N p^2(p-1) + N(N-1)(p-1)^2.$$
   Since $p^k \ge \max(p^2, N+1)$ and $r_p \ge 3$, we have $n = p^2 p^{r_p k} \ge p^4(N+1)^2 > A_{\mathrm{cnt}}$ for every $p \ge 3, N \ge 1$. Moreover $p - 1 \mid (n - 1)$ and $p - 1 \mid (A_{\mathrm{cnt}} - 1)$, so $D := n - A_{\mathrm{cnt}} > 0$ is an exact positive multiple of $p - 1$.

2. **Domain Partition into Punctured Order-$p$ Lines & Involution $\iota$:**
   Partition $H \setminus \{e\}$ into $(n - 1)/(p - 1)$ disjoint blocks of size $p - 1$ (each paired into $(p - 1)/2$ disjoint $2$-cycles by a fixed-point-free involution $\iota : H \setminus \{e\} \to H \setminus \{e\}$, with $\iota(e) = e$):
   - **Color subspace $R_W$ (size $p^2$):** $\{e\}$ plus $p + 1$ blocks of size $p - 1$.
   - **Vertex blocks ($u \in V$, $p^2$ blocks of size $p - 1$ each):** Two designated blocks $U_0^\circ, U_1^\circ$ plus $p^2 - 2$ auxiliary blocks $U_{\mathrm{aux}}^\circ$. Set $R_{C_u} := R_W \sqcup U_0^\circ \sqcup U_1^\circ \sqcup U_{\mathrm{aux}}^\circ$ (size $p^3$).
   - **Edge blocks ($f = \{u, v\} \in E$, $2(p - 1)$ blocks of size $p - 1$ each):** $p - 1$ blocks forming $M_f$ (size $(p-1)^2$) and $p - 1$ blocks forming $P_f$ (size $(p-1)^2$). Set
     $$R_{f, 0} := \{e\} \sqcup U_0^\circ \sqcup V_0^\circ \sqcup M_f, \qquad R_{f, 1} := \{e\} \sqcup U_1^\circ \sqcup V_1^\circ \sqcup P_f \qquad (|R_{f,0}| = |R_{f,1}| = p^2).$$
   - **Dummy blocks:** $D/(p - 1)$ blocks of size $p - 1$.

3. **Relations of $\mathbb{H}_p(G)$:**
   - Unary identity pin $R_{\mathrm{id}} := \{e\}$ (size $1$),
   - Unary order-$p$ line pins $R_B := \{e\} \sqcup B$ (size $p$) for every block $B$ in the partition,
   - Single binary involution $R_{\mathrm{inv}} := \{(x, \iota(x)) : x \in H\} \subseteq H^2$ (size $n$),
   - Unary color plane $R_W$ (size $p^2$), vertex spaces $R_{C_u}$ (size $p^3$), and edge planes $R_{f, 0}, R_{f, 1}$ (size $p^2$).

   Notice every relation contains $e$ (or $(e, e)$ for $R_{\mathrm{inv}}$), so by Shifted-Group Equivalence, $\mathbb{H}_p(G) \in \mathrm{GroupPoly}(\mathcal{C}) \iff \mathbb{H}_p(G) \in \mathrm{CosetGen}(\mathcal{C})$. No finite-field arithmetic is used by the reduction ($O_p(\log N)$ space, $O_p(N^{r_p})$ time).

4. **Soundness:**
   Suppose $(H, \cdot)$ is any group polymorphism of $\mathbb{H}_p(G)$. Then $R_{\mathrm{id}}$ forces identity $e$, the $R_B$ force $x^p = e$ for all $x \in H$, and $R_{\mathrm{inv}}$ forces $(H, \cdot)$ abelian by Lemma 1.1; hence $(H, +) \cong (\mathbb{F}_p^d, +)$ is an $\mathbb{F}_p$-vector space in which every unary relation is a linear subspace.
   - $R_W$ is a $2$-dimensional subspace, having $p + 1$ lines $\mathbb{P}(R_W)$.
   - For each $u \in V$, $U_0 = \{0\} \cup U_0^\circ$ and $U_1 = \{0\} \cup U_1^\circ$ are distinct $1$-dimensional subspaces of the $3$-dimensional space $R_{C_u}$ disjoint from $R_W$. Thus $Q_u := U_0 + U_1$ has dimension $2$ and $Q_u + R_W = R_{C_u}$ has dimension $3$, so $\chi(u) := Q_u \cap R_W \in \mathbb{P}(R_W)$ is a unique $1$-dimensional line. Picking $w_u \in \chi(u) \setminus \{0\}$, there exist $u_0 \in U_0^\circ, u_1 \in U_1^\circ$ with $u_1 = u_0 + w_u$.
   - For any edge $f = \{u, v\} \in E$, if $\chi(u) = \chi(v)$ then $w_u = \lambda w_v$ for some $\lambda \in \mathbb{F}_p^\times$. Then $z := u_0 - \lambda v_0 = u_1 - \lambda v_1 \in R_{f, 0} \cap R_{f, 1} = \{0\}$, forcing $u_0 = \lambda v_0 \in U_0^\circ \cap V_0^\circ = \emptyset$, contradiction! Hence $\chi : V \to \mathbb{P}(R_W)$ is a proper $(p+1)$-coloring of $G$.

5. **Completeness:**
   Given a proper $(p+1)$-coloring $c : V \to \{0, \dots, p\}$, choose $p + 1$ line representatives $v^{(0)}, \dots, v^{(p)} \in \mathbb{F}_p^2 \setminus \{(0,0)\}$ and $N$ distinct $\alpha_1, \dots, \alpha_N \in \mathbb{F}_{p^k}^\times$. In $A := \mathbb{F}_p^2 \times \mathbb{F}_{p^k}^{r_p} \cong \mathbb{Z}_p^d$, map each punctured block bijectively onto a punctured $\mathbb{F}_p$-line (preserving $\iota \mapsto -\mathrm{id}$):
   - $\phi(R_W) = \mathbb{F}_p^2 \times \{\mathbf{0}\}$,
   - $\phi(U_0^\circ) = \{(0,0; t\pi_u)\}$, $\phi(U_1^\circ) = \{(t v^{(c(u))}; t\pi_u)\}$, $\phi(R_{C_u}) = \mathbb{F}_p^2 \times (\mathbb{F}_p \cdot \pi_u)$,
   - $\phi(M_f) = \{(0,0; s\pi_u + t\pi_v) : s, t \in \mathbb{F}_p^\times\}$, $\phi(P_f) = \{(s v^{(c(u))} + t v^{(c(v))}; s\pi_u + t\pi_v) : s, t \in \mathbb{F}_p^\times\}$.
   By Theorem 3, all $\pi$-projections across blocks are distinct; within each edge $f = \{u, v\}$, properness $c(u) \neq c(v)$ implies $v^{(c(u))}, v^{(c(v))}$ are $\mathbb{F}_p$-linearly independent, so $s v^{(c(u))} + t v^{(c(v))} \neq (0,0)$ for $s, t \in \mathbb{F}_p^\times$, making $\phi(M_f) \cap \phi(P_f) = \emptyset$. Extending $\phi$ to dummy blocks over the remaining punctured lines of $A$ and transporting addition gives a group polymorphism $(H, +) \cong (\mathbb{Z}_p^d, +)$ preserving every relation of $\mathbb{H}_p(G)$. $\square$

---

## 4. Proof of Theorem 4 (Unary Cyclic-Group Polymorphisms in $\mathsf{P}$)

Let $\mathbb{H} = \langle H; R_1, \dots, R_s \rangle$ be a unary structure with $|H| = n \ge 1$ and non-empty $R_i \subseteq H$ (empty relations are always preserved). A cyclic group $C_n \cong (\mathbb{Z}/n\mathbb{Z}, +)$ has **at most one** subgroup of each order $d \mid n$, namely $H_d := \{k(n/d) \bmod n : 0 \le k < d\}$. Therefore, a bijection $\phi : H \to \mathbb{Z}/n\mathbb{Z}$ transports $+$ to a cyclic group polymorphism of $\mathbb{H}$ iff every $d_i := |R_i|$ divides $n$ and $\phi(R_i) = H_{d_i}$ for all $i = 1, \dots, s$.

Equivalently, defining the signature map $\sigma_{\mathbb{H}}(x) := (1_{x \in R_1}, \dots, 1_{x \in R_s}) \in \{0, 1\}^s$ for $x \in H$ and $\sigma_{C_n}(y) := (1_{y \in H_{d_1}}, \dots, 1_{y \in H_{d_s}}) \in \{0, 1\}^s$ for $y \in \mathbb{Z}/n\mathbb{Z}$, such a bijection $\phi$ exists **if and only if** the two multisets $\{\!\{\sigma_{\mathbb{H}}(x) : x \in H\}\!\}$ and $\{\!\{\sigma_{C_n}(y) : y \in \mathbb{Z}/n\mathbb{Z}\}\!\}$ are equal! Sorting and matching the $n$ signatures (each of length $s$ bits, or hashed/radix-sorted in $O(ns)$ time) both decides Unary $\mathrm{GroupPoly}(\mathrm{Cyclic})$ and constructs an explicit cyclic group table in deterministic $O(n s \log n)$ time. $\square$

---

## 5. Verification Summary

- **Zero-Float Exact Python Verifier (`src/verify_odd_prime_group_poly.py`):** AST-audited zero floats, zero `/`, pure stdlib. Verifies: (1) $\mathbb{F}_9, \mathbb{F}_{27}$ ($p=3$) and $\mathbb{F}_{25}$ ($p=5$) BCH–Frobenius non-collision; (2) Burnside involution theorem + explicit non-abelian exponent-$3$ Heisenberg $H_{27}$ witness; (3) End-to-end $p=3$ reduction & explicit group table preservation on $K_1, K_2, K_3, K_4, C_5$ plus raw-relation $\mathbb{F}_3$ Gaussian-elimination UNSAT on $K_5$; (4) Exact Unary `GroupPoly(Cyclic)` $O(ns)$ solver on YES/NO instances for $n \in \{6, 12, 18, 24, 30\}$.
- **Zero-Dependency Lean 4.36.0 Kernel (`lean/OddPrimeGroupPoly.lean`):** Compiles with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, formalizing Burnside's FPF involution theorem, Shifted-Group Equivalence, non-abelian exponent-$3$ $H_{27}$, $4 \times 4$ Vandermonde + Frobenius reduction, Soundness Grassmann coloring extraction, domain-padding bounds, and Cyclic unique-subgroup divisibility.
