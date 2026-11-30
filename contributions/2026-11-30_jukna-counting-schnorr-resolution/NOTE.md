# Affirmative Resolution of Jukna's Problem 3 (Schnorr's Bound for Monotone Counting & Approximating Circuits) and Factor-of-2 Sharpening of Theorem 9

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-11-30  
**Target Paper:** Stasys Jukna, *Lower Bounds for Monotone Counting Circuits*, [`arXiv:1502.01865v1`](https://arxiv.org/abs/1502.01865v1) (revised Oct 2, 2018)  
**Target Repositories:** [`lluiseriksson/frontier-knowledge-hub`](https://github.com/lluiseriksson/frontier-knowledge-hub) (bridging to [`lluiseriksson/sunflower-base-certificates`](https://github.com/lluiseriksson/sunflower-base-certificates), [`lluiseriksson/spectral-graph-extremal-geometry`](https://github.com/lluiseriksson/spectral-graph-extremal-geometry), and `contributions/2026-11-29_fourier-depth-extensions/`)  
**Verification:** Pure-stdlib exact combinatorial/integer SHA-256 certificate suite (`OVERALL: ALL PASS`) + zero-dependency Lean 4.36.0 proof draft staged (`JuknaCountingSchnorr.lean`, compilation pending recovery of host Windows `lean.exe` stall on `PC-man` / ready for `lean -DwarningAsError=true` on `MSI`)  
**Licenses:** Text `CC-BY-4.0`, Code/Lean `MIT` (developed with transparent Google Antigravity AI assistance).

---

## 1. Summary of Results

In *Lower Bounds for Monotone Counting Circuits* (`arXiv:1502.01865`, revised Oct 2018), Stasys Jukna posed **Problem 3** (Section 10, p. 19):

> **Problem 3 (Jukna).** *Can Schnorr's argument for $\mathrm{C}(f)$ (giving $\mathrm{C}(f) \ge |\mathrm{mon}(f)| - 1$ for every separated polynomial $f$, e.g. $\mathrm{Clique}_{n,r}$) be extended to monotone counting circuits $\mathrm{C}_{0/1}(f)$?*

As Jukna emphasized in Remark 3 (p. 7), the classical obstruction is that under multiplicative idempotence ($x^2 = x$), $|\sup(f)|$ is **no longer monotone under multiplication**: two sub-circuits can have exponentially large supports $|B| = 2^{n-2}$ and $|C| = 2$ whose union-join $B * C$ collapses to a separated family of size $2$! Thus Schnorr's original cardinality argument ($|\mathrm{mon}(P_u)| = 1$ or $|\mathrm{mon}(P_w)| = 1$) **fails** under $x^2 = x$.

We bypass cardinality completely via a **Strong Entrywise Rectangle Collapse Lemma** and obtain four sharp results:

1. **Strong Entrywise Rectangle Collapse & Higher-Power Collapse (Theorem 1):** Even though $|B|$ and $|C|$ can both be large when $B * C \subseteq \mathcal{A}$ for a separated family $\mathcal{A}$, the union matrix $M_{b, c} = b \cup c$ **must collapse entrywise to rank 1**—either all rows are identical ($\forall b, c: b \cup c = b_0 \cup c$) or all columns are identical ($\forall b, c: b \cup c = b \cup c_0$). Moreover, for every higher power $j \ge 2$ arising from multi-path fan-out ($P_v^j H_j$), antichainness of $\mathcal{A}$ collapses $(S')^{* j} * \sup(H_j) = S^{* j} * \sup(H_j)$ for **every** nonempty subset $S' \subseteq S$.
2. **Complete Affirmative Resolution of Jukna's Problem 3 — Even for Approximating $\{\cup, *\}$-Circuits (Theorem 2):** For **every** polynomial $f$ whose support $\sup(f)$ is separated ($\forall a, b, c \in \sup(f): c \subseteq a \cup b \implies c \in \{a, b\}$), **every** $\{+, \times\}$-circuit counting $f$—and indeed **every** approximating $\{\cup, *\}$-circuit allowing **both** $x + x = x$ and $x^2 = x$ with $\sup(F) = \sup(f)$—requires at least $|\sup(f)| - 1$ **addition ($\cup$) gates**:
   $$\mathrm{C}_{0/1}(f) \;\ge\; \mathrm{C}_{0/1,+}(f) \;\ge\; \mathrm{C}_{+}^{\mathrm{approx}}(f) \;\ge\; |\sup(f)| - 1.$$
3. **Exact Addition-Gate Optimality & $2\times$ Sharpening of Jukna Corollary 3 (Corollaries 2.1–2.3):**
   - **Clique polynomial $\mathrm{Clique}_{n, r}$ ($r \ge 3$):** $\mathrm{C}_{0/1,+}(\mathrm{Clique}_{n, r}) = \mathrm{C}_{+}^{\mathrm{approx}}(\mathrm{Clique}_{n, r}) = \binom{n}{r} - 1$ (**EXACT**).
   - **Triangle polynomial $\Delta_n(x, y, z) = \sum_{i,j,k \in [m]} x_{ik} y_{kj} z_{ij}$ (Jukna Corollary 3):** $\Delta_n$ is separated, giving $\mathrm{C}_{0/1,+}(\Delta_n) = m^3 - 1$ (**EXACT**), sharpening Jukna's $\mathrm{C}_{0/1}(\Delta_n) \ge \frac{m^3}{2}$ by **$2\times$**, strengthening from total gates to addition gates alone, and replacing the half-page $(1,1)$-freeness case split with a 3-line proof.
   - **Partial $t$-$(n, m, 1)$ designs with $m \ge 2t - 1$** (e.g. all Steiner triple systems $STS(n)$, Reed–Solomon evaluation designs with $d \le \lfloor(n+1)/2\rfloor$): separated $\implies \mathrm{C}_{0/1,+}(f_{\mathcal{A}}) = |\mathcal{A}| - 1$ (**EXACT**).
4. **Factor-of-2 Gate-Count Sharpening of Jukna's Theorem 9 & Correction of Page-17 Typo (Theorem 3):** Grouping light cut edges by **gates** rather than edges in Jukna's $F \mapsto F'$ reduction (observing that every product gate incident to a light edge has fan-in **1** in $F'$) proves the sharp asymmetric bound
   $$|\min(f)| \;\le\; 2kl \cdot s_+ \;+\; kl^2 \cdot s_\times \qquad (\forall 1 \le k \le l).$$
   For all $l \ge 2$ this yields $\mathrm{C}_{0/1}(f) \ge \dfrac{|\min(f)|}{kl^2}$ (**$2\times$ tighter** than Jukna's $\frac{|\min(f)|}{2kl^2}$, while also correcting the typo $\frac{|\min(f)|}{2lk^2}$ at the top of p. 17), and for $k = l = 1$ (e.g. $PG(2, q)$) sharpens $2(s_+ + s_\times) \ge |\min(f)|$ to $2 s_+ + s_\times \ge |\min(f)|$.

---

## 2. Updated Axiom Hierarchy (Completing Jukna's Table 1)

| Circuit Model | $x+x=x$ | $x^2=x$ | $x+xy=x$ | Structural Invariant | Schnorr Bound $s_+ \ge |\sup(f)| - 1$ on Separated $f$ |
|---|:---:|:---:|:---:|---|---|
| Computing | — | — | — | $F = f$ | **Holds** (Schnorr 1976 [17]) |
| **Counting** | — | ✓ | — | $\overline{F} = \overline{f}$ | **Holds — Proved in Theorem 2 (Jukna Problem 3)** |
| **Approximating** | ✓ | ✓ | — | $\sup(F) = \sup(f)$ | **Holds — Proved in Theorem 2 (stronger than Problem 3)** |
| Tropical | ✓ | — | ✓ | $\mathrm{Min}(F) = \mathrm{Min}(f)$ | **Holds** for multilinear $f$ (Jukna 2014 [13]) |
| Deciding / Boolean | ✓ | ✓ | ✓ | $\min(F) = \min(f)$ | Rectangle collapse breaks at $b_1 \cup c_2 \supsetneq a_1, b_2 \cup c_1 \supsetneq a_1$ (absorption $x + xy = x$) |

---

## 3. Main Theorems & Complete Proofs

### Definition (Support-Separated Family)
A family of finite sets $\mathcal{A} \subseteq 2^X$ is **separated** if for all $a, b, c \in \mathcal{A}$,
$$c \subseteq a \cup b \implies c \in \{a, b\}.$$
A polynomial $f$ is **support-separated** if $\mathcal{A} = \sup(f)$ is separated. (For multilinear $f$, this coincides verbatim with Schnorr's definition in Jukna Section 10.) Note immediately that every separated family $\mathcal{A}$ is an **antichain** ($c \subseteq a \implies c \subseteq a \cup a \implies c = a$), and every subfamily $\mathcal{A}' \subseteq \mathcal{A}$ of a separated family is separated.

---

### Theorem 1 (Strong Entrywise Rectangle Collapse & Higher-Power Collapse)
Let $\mathcal{A} \subseteq 2^X$ be separated.
1. **(Higher-Power Collapse):** Let $j \ge 2$ and let $S, D \subseteq 2^X$ be nonempty families such that $S^{* j} * D \subseteq \mathcal{A}$. Then for every $d \in D$ and all $s_0, s_1, \dots, s_j \in S$,
   $$s_1 \cup \dots \cup s_j \cup d = s_0 \cup d.$$
   Consequently, for **every** nonempty subfamily $\emptyset \neq S' \subseteq S$, $(S')^{* j} * D = S^{* j} * D$.
2. **(Strong Entrywise Rectangle Collapse):** Let $B, C \subseteq 2^X$ be nonempty families such that $B * C \subseteq \mathcal{A}$. Then at least one of the following holds:
   - *(Identical Rows):* There exists $b_0 \in B$ such that $b \cup c = b_0 \cup c$ for **all** $b \in B$ and **all** $c \in C$;
   - *(Identical Columns):* There exists $c_0 \in C$ such that $b \cup c = b \cup c_0$ for **all** $b \in B$ and **all** $c \in C$.

*Proof.*
**(1)** Fix $d \in D$ and any $s, t \in S$. Because $j \ge 2$, the three sets
$$s \cup d = \underbrace{s \cup \dots \cup s}_{j} \cup d, \qquad t \cup d = \underbrace{t \cup \dots \cup t}_{j} \cup d, \qquad s \cup t \cup d = s \cup \underbrace{t \cup \dots \cup t}_{j-1} \cup d$$
all belong to $S^{* j} * D \subseteq \mathcal{A}$. Since $s \cup d \subseteq s \cup t \cup d$ and $t \cup d \subseteq s \cup t \cup d$, the antichain property of $\mathcal{A}$ forces $s \cup d = s \cup t \cup d = t \cup d$. By induction on $j$, $s_1 \cup \dots \cup s_j \cup d = s_0 \cup d$ for all $s_0, s_1, \dots, s_j \in S$. Thus every $d \in D$ produces the exact same single set $s_0 \cup d$ regardless of which nonempty $S' \subseteq S$ is chosen.

**(2)** First consider any $2 \times 2$ submatrix on $\{b_1, b_2\} \times \{c_1, c_2\} \subseteq B \times C$, writing $a_{ij} := b_i \cup c_j \in \mathcal{A}$. Observe that
$$a_{12} = b_1 \cup c_2 \subseteq b_1 \cup c_1 \cup b_2 \cup c_2 = a_{11} \cup a_{22}, \qquad a_{21} = b_2 \cup c_1 \subseteq a_{11} \cup a_{22}.$$
By separatedness of $\mathcal{A}$, both $a_{12}, a_{21} \in \{a_{11}, a_{22}\}$.
- If $a_{11} = a_{22}$, then $a_{11} = a_{12} = a_{21} = a_{22}$ (both identical rows and identical columns hold on this $2\times 2$).
- If $a_{11} \neq a_{22}$:
  - We cannot have $a_{12} = a_{21} = a_{11}$, because then $a_{22} = b_2 \cup c_2 \subseteq (b_1 \cup c_2) \cup (b_2 \cup c_1) = a_{12} \cup a_{21} = a_{11}$, contradicting the antichain property ($a_{22} = a_{11}$).
  - Symmetrically, we cannot have $a_{12} = a_{21} = a_{22}$ (which forces $a_{11} \subseteq a_{22}$, contradiction).
  - Therefore **either** $(a_{12} = a_{11} \text{ and } a_{21} = a_{22})$ [identical columns] **or** $(a_{12} = a_{22} \text{ and } a_{21} = a_{11})$ [identical rows].

Now promote this $2 \times 2$ property to all of $B \times C$. Pick any $b_0 \in B$ and $c_0 \in C$.
- If every pair $(b, c)$ satisfies $b \cup c = b \cup c_0$, we are in the *Identical Columns* case.
- Otherwise, there exist $b_1 \in B$ and $c_1, c_2 \in C$ such that $b_1 \cup c_1 \neq b_1 \cup c_2$. Then for **every** $b \in B$, the $2 \times 2$ submatrix on $\{b_1, b\} \times \{c_1, c_2\}$ cannot have identical columns (since row $b_1$ is nonconstant on $\{c_1, c_2\}$), so it **must** have identical rows:
  $$b \cup c_1 = b_1 \cup c_1 \qquad\text{and}\qquad b \cup c_2 = b_1 \cup c_2 \qquad (\forall b \in B).$$
  Now take **any** $c \in C$. Since $b_1 \cup c_1 \neq b_1 \cup c_2$, we have either $b_1 \cup c \neq b_1 \cup c_1$ or $b_1 \cup c \neq b_1 \cup c_2$ (say $b_1 \cup c \neq b_1 \cup c_r$, $r \in \{1, 2\}$). Applying the $2 \times 2$ lemma to $\{b_1, b\} \times \{c_r, c\}$ again rules out identical columns and forces $b \cup c = b_1 \cup c$ for every $b \in B$. Setting $b_0 := b_1$ yields the *Identical Rows* case. $\square$

---

### Theorem 2 (Complete Resolution of Jukna's Open Problem 3)
Let $f$ be any polynomial with separated support $\mathcal{A} = \sup(f)$. Then every approximating $\{\cup, *\}$-circuit (and hence every $\{+, \times\}$-circuit counting $f$) producing $F$ with $\sup(F) = \mathcal{A}$ has at least $|\mathcal{A}| - 1$ addition ($\cup$) gates:
$$\mathrm{C}_{0/1}(f) \;\ge\; \mathrm{C}_{0/1,+}(f) \;\ge\; \mathrm{C}_{+}^{\mathrm{approx}}(f) \;\ge\; |\sup(f)| - 1.$$

*Proof.* We work in the support semiring $(2^X, \cup, *)$, where every gate $u$ produces a nonempty family $S_u = \sup(P_u) \subseteq 2^X$, input variables produce singletons $\{\{x_i\}\}$, addition gates produce $S_u \cup S_w$, and multiplication gates produce $S_u * S_w$. We allow arbitrary unary monomial-multiplication gates $v = m_a \times w$ (producing $\{a\} * S_w$, using $0$ addition gates) and constant monomials $m_a$ (producing $\{a\}$, $0$ addition gates). We prove by induction on the number of addition gates $s_+(\mathcal{F})$ that every circuit $\mathcal{F}$ with separated output support $\mathcal{A} = \sup(\mathcal{F})$ satisfies $|\mathcal{A}| \le s_+(\mathcal{F}) + 1$.

**Base case ($s_+ = 0$):** Without addition gates, every gate produces a singleton support, so $|\mathcal{A}| = 1 = 0 + 1$.

**Step 1 (Unary Multiplication Reduction — preserves $\sup(\mathcal{F}) = \mathcal{A}$ and $s_+$):**  
While $\mathcal{F}$ contains a binary multiplication gate $v = u \times w$, replace $v$ by a new indeterminate $y$ to expand the circuit output support as
$$\sup(\mathcal{F}) = \mathcal{A} = \sup(R) \cup \bigcup_{j=1}^k \bigl(S_v^{* j} * D_j\bigr),$$
where $D_1, \dots, D_k$ and $\sup(R)$ are families of supports independent of $v$ (each $D_j$ is the union of products of supports along $j$-path parse-subcircuits visiting $v$ exactly $j$ times).
- For every $j \ge 2$ with $D_j \neq \emptyset$, since $S_v^{* j} * D_j \subseteq \mathcal{A}$, Theorem 1(1) guarantees that replacing $v$ by **any** nonempty $S_v' \subseteq S_v$ leaves $(S_v')^{* j} * D_j = S_v^{* j} * D_j$ completely unchanged!
- If $D_1 = \emptyset$, pick any $b_0 \in S_u, c_0 \in S_w$ and replace $v$ by the constant monomial $m_{b_0 \cup c_0}$ (so $\emptyset \neq S_v' = \{b_0 \cup c_0\} \subseteq S_v$). Then $\sup(\mathcal{F}') = \mathcal{A}$.
- If $D_1 \neq \emptyset$, apply Theorem 1(2) to $B = S_u$ and $E = S_w * D_1$ (since $B * E = S_u * S_w * D_1 = S_v * D_1 \subseteq \mathcal{A}$):
  - *Case A (Identical Rows):* $\exists b_0 \in S_u$ with $b \cup e = b_0 \cup e$ for all $b \in S_u, e \in S_w * D_1$. Replace gate $v = u \times w$ by the **unary** gate $v' = m_{b_0} \times w$. Then $\emptyset \neq S_{v'} = \{b_0\} * S_w \subseteq S_v$ preserves all $j \ge 2$ terms, while $S_{v'} * D_1 = \{b_0\} * E = B * E = S_v * D_1$ preserves $j = 1$. Hence $\sup(\mathcal{F}') = \mathcal{A}$!
  - *Case B (Identical Columns):* $\exists e_0 = c_0 \cup d_0 \in S_w * D_1$ ($c_0 \in S_w, d_0 \in D_1$) such that $b \cup c \cup d = b \cup c_0 \cup d_0$ for **all** $b \in S_u, c \in S_w, d \in D_1$. Specializing to $c = c_0$ gives $b \cup c_0 \cup d = b \cup c_0 \cup d_0$, hence $b \cup c \cup d = b \cup c_0 \cup d$ for all $b \in S_u, c \in S_w, d \in D_1$. Replace gate $v = u \times w$ by the **unary** gate $v' = u \times m_{c_0}$. Then $\emptyset \neq S_{v'} = S_u * \{c_0\} \subseteq S_v$ preserves all $j \ge 2$ terms, while $S_{v'} * D_1 = S_u * \{c_0\} * D_1 = S_u * S_w * D_1 = S_v * D_1$ preserves $j = 1$. Hence $\sup(\mathcal{F}') = \mathcal{A}$!

Repeating until no binary multiplication gates remain yields a circuit $\mathcal{F}'$ with **only unary multiplication gates**, at most $s_+$ addition gates, and $\sup(\mathcal{F}') = \mathcal{A}$.

**Step 2 (Bottom-Most Addition Gate Elimination):**  
In $\mathcal{F}'$, choose an addition gate $u = g_1 + g_2$ with no addition gates strictly below it. Because all multiplication gates below $u$ are unary, $S_{g_1} = \{b_1\}$ and $S_{g_2} = \{b_2\}$ are singletons, so $S_u = \{b_1, b_2\}$. Furthermore, because **all** multiplication gates in $\mathcal{F}'$ are unary, every directed path from $u$ to the output visits $u$ at most once (no $j \ge 2$ terms can occur!), so
$$\mathcal{A} = \sup(\mathcal{F}') = (\{b_1, b_2\} * D) \cup \sup(R),$$
where $D$ and $\sup(R)$ are independent of $u$.
- If $D = \emptyset$ or $b_1 = b_2$, replacing $u$ by $g_1$ removes addition gate $u$ while keeping $\sup(\mathcal{F}'') = \mathcal{A}$; induction gives $|\mathcal{A}| \le (s_+ - 1) + 1 = s_+ < s_+ + 1$.
- Otherwise, apply Theorem 1(2) to $B = \{b_1, b_2\}$ and $C = D$ (since $\{b_1, b_2\} * D \subseteq \mathcal{A}$):
  - *Subcase 1 (Identical Rows):* $b_1 \cup d = b_2 \cup d$ for all $d \in D$. Replacing $u$ by $g_1$ removes addition gate $u$ with $\sup(\mathcal{F}'') = (\{b_1\} * D) \cup \sup(R) = \mathcal{A}$; induction gives $|\mathcal{A}| \le s_+$.
  - *Subcase 2 (Identical Columns):* $\exists d_0 \in D$ such that $b_1 \cup d = b_1 \cup d_0$ and $b_2 \cup d = b_2 \cup d_0$ for all $d \in D$. Replacing $u$ by $g_1$ yields a circuit $\mathcal{F}''$ with at most $s_+ - 1$ addition gates and output support
    $$\mathcal{A}'' := \sup(\mathcal{F}'') = \{b_1 \cup d_0\} \cup \sup(R) \subseteq \mathcal{A}.$$
    Since $\mathcal{A}'' \subseteq \mathcal{A}$, $\mathcal{A}''$ is **separated**! By the induction hypothesis on $\mathcal{F}''$, $|\mathcal{A}''| \le (s_+ - 1) + 1 = s_+$. Finally,
    $$\mathcal{A} = \{b_1 \cup d_0, \; b_2 \cup d_0\} \cup \sup(R) = \mathcal{A}'' \cup \{b_2 \cup d_0\} \implies |\mathcal{A}| \le |\mathcal{A}''| + 1 \le s_+ + 1. \qquad \square$$

---

### Corollaries 2.1–2.3 (Exact Addition-Gate Complexity of Cliques, Triangles, & Partial Designs)
1. **($r$-Clique Polynomial $\mathrm{Clique}_{n, r}$, $r \ge 3$):** Two distinct $r$-cliques $C_1 \neq C_2$ contain vertices $u \in C_1 \setminus C_2$ and $v \in C_2 \setminus C_1$ whose edge $uv \notin E(C_1) \cup E(C_2)$, so any $r$-clique $C_3 \subseteq E(C_1) \cup E(C_2)$ avoids either $u$ or $v$ (in fact cannot take vertices from both $C_1 \setminus C_2$ and $C_2 \setminus C_1$), forcing $C_3 \in \{C_1, C_2\}$. By Theorem 2,
   $$\mathrm{C}_{0/1,+}(\mathrm{Clique}_{n, r}) = \mathrm{C}_{+}^{\mathrm{approx}}(\mathrm{Clique}_{n, r}) = \binom{n}{r} - 1.$$
2. **(Triangle Polynomial $\Delta_n$, $n = 3m^2$ — $2\times$ Sharpening of Jukna Corollary 3):** Every monomial of $\Delta_n(x, y, z) = \sum_{i,j,k \in [m]} x_{ik} y_{kj} z_{ij}$ is a 3-edge set $\{x_{ik}, y_{kj}, z_{ij}\}$ uniquely determined by any 2 of its edges. For any two distinct triangles $T_1, T_2$ and any triangle $T_3 \subseteq T_1 \cup T_2$, pigeonhole places at least 2 of the 3 edges of $T_3$ into the same $T_r$ ($r \in \{1, 2\}$), forcing $T_3 = T_r$. Thus $\Delta_n$ is separated, and Theorem 2 gives
   $$\mathrm{C}_{0/1,+}(\Delta_n) = \mathrm{C}_{+}^{\mathrm{approx}}(\Delta_n) = m^3 - 1,$$
   sharpening Jukna's Corollary 3 ($\mathrm{C}_{0/1}(\Delta_n) \ge \frac{m^3}{2}$) by **$2\times$** and strengthening from total gates to addition gates alone.
3. **(Partial $t$-$(n, m, 1)$ Designs with $m \ge 2t - 1$):** Any $c \in \mathcal{A}$ with $c \subseteq a \cup b$ satisfies $|c \cap a| + |c \cap b| \ge |c| = m \ge 2t - 1$, so by pigeonhole $|c \cap a| \ge t$ or $|c \cap b| \ge t$; since $\lambda = 1$, $c \in \{a, b\}$. Hence $\mathcal{A}$ is separated and $\mathrm{C}_{0/1,+}(f_{\mathcal{A}}) = |\mathcal{A}| - 1$ (covering all Steiner triple systems $STS(n)$ at $m = 3, t = 2$, and Reed–Solomon polynomial designs with degree $< d \le \lfloor(n+1)/2\rfloor$).

---

### Theorem 3 (Factor-of-2 Gate-Count Sharpening of Jukna's Theorem 9)
Let $1 \le k \le l$ be integers, and let $f$ be a $(k, l)$-free polynomial counted (or approximated) by a $\{+, \times\}$-circuit $\mathcal{F}$ with $s_+$ addition gates and $s_\times$ multiplication gates ($s = s_+ + s_\times$). Then
$$|\min(f)| \;\le\; 2kl \cdot s_+ \;+\; kl^2 \cdot s_\times.$$
In particular:
- For every $l \ge 2$: $\mathrm{C}_{0/1}(f) \;\ge\; \dfrac{|\min(f)|}{k l^2}$ (**$2\times$ sharper** than Jukna's Theorem 9 bound $\frac{|\min(f)|}{2kl^2}$, also correcting the misprint $\frac{|\min(f)|}{2lk^2}$ on p. 17).
- For $k = l = 1$ (e.g. bipartite incidence graph of $PG(2, q)$): $2 s_+ + s_\times \ge |\min(f)|$.

*Proof.* Follow Jukna's transformation $\mathcal{F} \mapsto \mathcal{F}'$ (p. 16): for every multiplication gate $v = u \times w$ having at least one small input ($|\min(P_u)| \le l$), delete one such incoming edge so $v$ becomes a **fan-in 1 (unary)** gate in $\mathcal{F}'$. As Jukna proved, the set $E$ of edges $e = (u, v)$ in $\mathcal{F}'$ that are the last edge on some input-output path with $|\min(P_u)| \le k$ and $|\min(P_v)| > k$ forms a cut of $\mathcal{F}'$ (assuming $|\min(f)| > k$; if $|\min(f)| \le k$ and $s \ge 1$ the bound holds trivially), and satisfies:
- If $v$ is an **addition gate**, each incoming edge $e \in E$ into $v$ satisfies $|\min(P_u Q_e)| \le kl$. Since $v$ has fan-in $2$, gate $v$ contributes at most $2kl$ sets to $\bigcup_{e \in E} \min(P_u Q_e)$.
- If $v$ is a **multiplication gate** incident to some edge $e = (u, v) \in E$, then $|\min(P_u)| \le k \le l$, so $v$ had at least one small input in $\mathcal{F}$ and therefore has **fan-in exactly $1$ in $\mathcal{F}'$**! Hence $v$ is incident to **at most one** edge in $E$, contributing at most $kl^2$ sets to $\bigcup_{e \in E} \min(P_u Q_e)$.

Summing over the $s_+$ addition gates and $s_\times$ multiplication gates instead of $2s$ edges immediately yields
$$|\min(f)| \;\le\; \sum_{e \in E} |\min(P_u Q_e)| \;\le\; 2kl \cdot s_+ \;+\; kl^2 \cdot s_\times. \qquad \square$$

---

## 4. Verification & Reproducibility

- **Pure-Stdlib Exact Verifier:** [`src/verify_jukna_schnorr.py`](src/verify_jukna_schnorr.py) emits [`certs/jukna_schnorr_certs.json`](certs/jukna_schnorr_certs.json) with zero floats, exhaustively checking Theorem 1 (including the exponential-cardinality counterexample to Schnorr's original $|B|=1 \lor |C|=1$ step under $x^2=x$), algorithmically executing Theorem 2's constructive circuit reduction on circuits with fan-out $> 1$, squaring gates, and $2 \times 2$ non-singleton collapsing products (Fano plane $STS(7)$, $\mathrm{Clique}_{4,3}$, $\Delta_2$), verifying Corollaries 2.1–2.3 ($\mathrm{Clique}_{n,r}$, $\Delta_m$, $STS(7)$, $STS(9)$, Reed–Solomon designs), and verifying Theorem 3's gate-count sharpening.
- **Lean 4.36.0 Formal Proof Draft (Staged — Compile Pending):** [`lean/JuknaCountingSchnorr.lean`](lean/JuknaCountingSchnorr.lean) formally encodes `IsSeparated`, `separated_antichain`, `separated_2x2_collapse`, `strong_entrywise_rectangle_collapse`, `higher_power_collapse`, the unary-circuit inductive bound `s_+ >= |sup(F)| - 1`, and Theorem 3's factor-of-2 gate-count inequality. *Honest status:* staged pending host Windows `lean.exe` stall recovery on `PC-man` (ready to compile immediately with `lean -DwarningAsError=true` on `MSI` or the next clear `PC-man` cycle).
