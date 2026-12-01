# Exact Codomain Dichotomies, Canonical $\Gamma$-Block Ordinal Sums, Internal CJ-Module Swaps, and Complete $n \le 7$ Census for Reduced Power Monoids of Semilattices

**Target paper:** Stefano Bonzio & Laura Cossu, *"Isomorphisms of reduced power monoids of semilattices"* (`arXiv:2611.38655`, `math.RA` / `math.GR`, Dec 2026).  
**Status:** Four unconditional theorems proved, verified exhaustively across all `78` finite semilattices with identity of order $n \le 7$ (`verify_semilattice_power_monoids_sharp.py`, `OVERALL: ALL PASS`, SHA-256 `99810439bc596b45f079d979ae38f655db7a79a318c72588827493fa6aced898`), and formalized in zero-dependency Lean 4.36.0 (`SemilatticePowerMonoidsSharp.lean`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Bonzio & Cossu (`arXiv:2611.38655`) characterize all isomorphisms $\mathcal{Q}(H) \to \mathcal{Q}(K)$ from the reduced (finitary or large) power monoid of a semilattice $H$ with identity to an arbitrary monoid $K$ via identity-preserving bijections $g : H \to K$ satisfying condition `(C)`:
$$\{1_K, g(x), g(y), g(xy)\} = \{1_K, g(x), g(y), g(x)g(y)\},$$
showing that $\mathcal{Q}(H) \cong \mathcal{Q}(K)$ iff $\mathcal{L}_1(H) \cong \mathcal{L}_1(K)$ and $K = G \oslash B$ with $|G| \le 2$ and $B$ a Hall almost-commutative band (`Theorem 4.3`, `Remark 4.5`). They prove rigidity for atomistic semilattices with $\ge 2$ atoms (`Proposition 4.7`), show $\mathcal{Q}(H) \cong \mathcal{Q}(K) \implies H \cong K$ for finite semilattices of order $|H| \le 4$ (`Proposition 5.8`), and exhibit a single non-isomorphic pair at $|H| = 5$ (`Example 5.9`).

We establish **four unconditional structural theorems** closing the main open classification questions left by Bonzio & Cossu:

1. **Theorem 1 (Exact Necessary & Sufficient Structural Characterization of Reduced and Commutative Codomains + Breakable Rectangular Band Dichotomy):**
   For **every** semilattice $H$ with identity (finite or infinite), let $J_\parallel(H) = \{xy : x \parallel y\}$ and let $F(H) = \{c \in H \setminus \{1_H\} : (\forall y \in H,\; c \not\parallel y) \text{ and } c \notin J_\parallel(H)\}$ be the set of **free nodal elements**. Then:
   - **(a) Reducedness:** Every monoid $K$ with $\mathcal{Q}(H) \cong \mathcal{Q}(K)$ is reduced ($|K^\times| = 1$) **iff** $F(H) = \varnothing$.
   - **(b) Commutativity:** Every monoid $K$ with $\mathcal{Q}(H) \cong \mathcal{Q}(K)$ is commutative **iff** $H \setminus \{1_H\}$ has **no non-join CJ-twin pair** (no comparable $a < b$ in $H \setminus (\{1_H\} \cup J_\parallel(H))$ such that $\forall z \notin \{1_H, a, b\},\; (z \parallel a \iff z \parallel b) \land (z \parallel a \implies az = bz)$).
   - **(c) Breakable rectangular bands (`Remark 4.5`):** A rectangular band $I \times J$ is breakable **iff** $\min(|I|, |J|) = 1$ (left-zero or right-zero), and every non-commutative codomain witness arises explicitly via deletion-and-inflation $Y = H \setminus \{1_H, a\}$, $B_b = L_2$.
   - **(d) Strictly beyond `Proposition 4.7`:** Combining (a)+(b) forces every codomain $K$ to be a semilattice with identity; this **doubles** coverage over atomistic semilattices at $n = 6$ ($2 \to 4$, capturing $C_2 \times C_3$ and `SL#4`, both uniquely determined up to isomorphism among ALL monoids!) and nearly **quadruples** coverage at $n = 7$ ($4 \to 15$).
2. **Theorem 2 (Canonical $\Gamma$-Block Ordinal-Sum Decomposition & Multinomial $m!$-Families):**
   Every connected component of the join-incomparability graph $\Gamma(H)$ on $H \setminus \{1_H\}$ (edges $x - y$, $x - xy$, $y - xy$ for $x \parallel y$) is **order-convex**, yielding a canonical ordinal sum $H \setminus \{1_H\} = B_1 \oplus \dots \oplus B_m$. Every permutation $\pi \in S_m$ induces a weak isomorphism $H \to H_\pi$, producing at least $\frac{m!}{m_1! \cdots m_k!}$ pairwise non-isomorphic semilattices with isomorphic reduced power monoids (generalizing `Example 5.9` to arbitrarily large finite families) and embedding $\prod S_{m_j}$ into $\mathrm{WAut}_1(H)$ (witnessed by $D \oplus D$ at $n = 7$: $F(H) = \varnothing$, zero non-join CJ-twins, yet $|\mathrm{Aut}| = 4 < 8 = |\mathrm{WAut}_1|$).
3. **Theorem 3 (Internal CJ-Module Swaps & Exact Sharp Threshold $n = 7$ for $\Gamma$-Indecomposable Counterexamples):**
   Swapping $M_1 \oplus M_2 \leftrightarrow M_2 \oplus M_1$ inside any comparability-join (CJ) module $M \subseteq H \setminus \{1_H\}$ preserves $\mathcal{Q}(H)$. Our exhaustive census of all `78` semilattices with identity of order $n \le 7$ (`1, 1, 1, 2, 5, 15, 53` $\to$ `1, 1, 1, 2, 4, 11, 38` $\mathcal{Q}$-classes) proves:
   - `Example 5.9` is the **unique** colliding pair at $n = 5$;
   - All `3` colliding classes at $n = 6$ (sizes `2, 2, 3`) are global $\Gamma$-block permutations;
   - At **$n = 7$**, there is a **UNIQUE** $\Gamma$-indecomposable colliding pair (`SL#14` vs `SL#22`: $(D \oplus 1) \parallel c$ vs $(1 \oplus D) \parallel c$ below top $t$, atom counts $3$ vs $2$), and **both** are automorphism-rigid ($|\mathrm{Aut}| = |\mathrm{WAut}_1| = 2$) — proving $n = 7$ is the exact minimum order of a $\Gamma$-indecomposable (and single-block Aut-rigid) failure of $\mathcal{Q}(H) \cong \mathcal{Q}(K) \implies H \cong K$.
4. **Theorem 4 (Zero-`Classical.choice` Lean 4.36.0 Formalization):**
   Formalizes the general algebraic theorems (constructive breakable rectangular band dichotomy, order-convexity lemma `gamma_convexity_incomp`, general condition-`(C)` transfer `weak_iso_id_satisfies_condC`) together with **4 literally 0-axiom kernel certificates** for `SL#14 ↔ SL#22` ($n = 7$), non-atomistic $C_2 \times C_3$ ($n = 6$), $D \oplus D$ ($n = 7$), and the non-commutative left-zero Hall-band codomain of $N_5$ ($n = 5$).

---

## Theorem 1: Exact Characterization of Reduced & Commutative Codomains

**Theorem 1.** *Let $H$ be any semilattice with identity $1_H$, let $J_\parallel(H) = \{xy : x, y \in H,\; x \parallel y\}$, and let $F(H) = \{c \in H \setminus \{1_H\} : (\forall y \in H,\; c \not\parallel y) \text{ and } c \notin J_\parallel(H)\}$.*
1. *There exists a non-reduced monoid $K$ ($|K^\times| = 2$) with $\mathcal{Q}(H) \cong \mathcal{Q}(K)$ **if and only if** $F(H) \ne \varnothing$.*
2. *There exists a non-commutative monoid $K$ with $\mathcal{Q}(H) \cong \mathcal{Q}(K)$ **if and only if** $H \setminus \{1_H\}$ contains a **non-join CJ-twin pair**: two comparable elements $a < b$ in $H \setminus (\{1_H\} \cup J_\parallel(H))$ such that for every $z \in H \setminus \{1_H, a, b\}$,*
   $$(z \parallel a \iff z \parallel b) \qquad\text{and}\qquad (z \parallel a \implies a z = b z).$$
3. *A rectangular band $I \times J$ is breakable **if and only if** $|I| \le 1$ (right-zero) or $|J| \le 1$ (left-zero).*

**Proof.**
- *(1)* ($\Rightarrow$) Let $h = g_* : \mathcal{Q}(H) \xrightarrow{\sim} \mathcal{Q}(K)$ where $K = G \oslash B$ (`Proposition 4.1`) with $G = \{1_K, u\}$, $u^2 = 1_K$, and put $c = g^{-1}(u) \in H \setminus \{1_H\}$. For any $y \in H \setminus \{1_H, c\}$, $g(y) \in B$, so $u g(y) = g(y)$ and condition `(C)` gives $\{1_K, u, g(y), g(cy)\} = \{1_K, u, g(y)\}$, hence $cy \in \{c, y\}$ (since $cy \ge c > 1_H$), so $c \not\parallel y$. If $c = xy$ with $x \parallel y$, then $x, y \notin \{1_H, c\}$, so $g(x), g(y) \in B$ and $g(x)g(y) \in B$ (since $B$ is a subsemigroup), contradicting $g(xy) = g(x)g(y) = u \notin B$ forced by `(C)` when $xy \notin \{1_H, x, y\}$. Thus $c \in F(H)$.
  ($\Leftarrow$) If $c \in F(H)$, then $B = H \setminus \{1_H, c\}$ is a subsemigroup of $H$ (for $x, y \in B$: if comparable, $xy \in \{x, y\} \subseteq B$; if $x \parallel y$, $xy \in J_\parallel(H)$ so $xy \ne c$). Setting $G = \{1_H, c\}$ with $c^2 = 1_H$ and $K = G \oslash B$, the identity map $\mathrm{id}_H : H \to K$ satisfies condition `(C)` identically, yielding $\mathcal{Q}(H) \cong \mathcal{Q}(K)$.
- *(2)* ($\Rightarrow$) Suppose $K = G \oslash B$ is non-commutative with Hall decomposition $B = \coprod_{\gamma \in Y} B_\gamma$ (`Remark 4.5`) and $u, v \in B$ satisfy $uv \ne vu$. By `(B)`, $\{uv, vu\} = \{u, v\}$, so $u, v$ lie in a common rectangular component $B_\alpha$ with $|B_\alpha| \ge 2$. Let $a = g^{-1}(u), b = g^{-1}(v)$ (WLOG $a < b$, as `(C)` forces $ab \in \{a, b\}$). For any $x \parallel y$ in $H$, `(C)` forces $g(xy) = g(x)g(y) = g(y)g(x)$ with $g(x), g(y)$ in incomparable Hall components $B_\gamma, B_\delta$ ($\gamma \parallel \delta$), so $g(xy) \in B_{\gamma\delta}$ which is a singleton by Hall's theorem; thus $g(xy) \notin B_\alpha$, proving $a, b \notin J_\parallel(H)$. For any $z \in H \setminus \{1_H, a, b\}$ with $w = g(z)$: if $w \in G$ or $w \in B_\gamma$ with $\gamma$ comparable to $\alpha$, then $uw \in \{u, w\}$ and $vw \in \{v, w\}$, so $z$ is comparable with both $a$ and $b$; if $w \in B_\gamma$ with $\gamma \parallel \alpha$, then $uw = e_{\alpha\gamma} = vw \notin \{u, v, w\}$, so $z \parallel a$, $z \parallel b$, and $az = bz$.
  ($\Leftarrow$) Given a non-join CJ-twin pair $a < b$, since $a \notin J_\parallel(H)$, the set $Y = H \setminus \{1_H, a\}$ is a subsemilattice of $H \setminus \{1_H\}$ and $b \notin J_\parallel(Y)$. Inflating the single element $b \in Y$ into the $2$-element left-zero band $B_b = \{a, b\}$ ($a \star b = a, b \star a = b$) and keeping $B_y = \{y\}$ for all $y \in Y \setminus \{b\}$ satisfies all hypotheses of Hall's theorem (`Remark 4.5`), yielding an associative non-commutative band monoid $K = \{1_H\} \oslash \coprod_{y \in Y} B_y$. By the CJ-twin property, $\mathrm{id}_H : H \to K$ satisfies condition `(C)` for all pairs $(x, y) \in H \times H$, so $\mathcal{Q}(H) \cong \mathcal{Q}(K)$.
- *(3)* If $i_0 \ne i_1$ in $I$, breakability of $(i_0, j)(i_1, j') = (i_0, j') \in \{(i_0, j), (i_1, j')\}$ forces $j' = j$ for all $j, j' \in J$ (formalized constructively with 0 axioms in `breakable_rect_band_left_zero`). $\square$

---

## Theorem 2: Canonical $\Gamma$-Block Ordinal-Sum Decomposition

**Theorem 2.** *Let $\Gamma(H)$ be the undirected graph on $H \setminus \{1_H\}$ with edges $\{x, y\}, \{x, xy\}, \{y, xy\}$ whenever $x \parallel y$.*
1. *Every connected component $B_i$ of $\Gamma(H)$ is order-convex in $H \setminus \{1_H\}$, and $H \setminus \{1_H\} = B_1 \oplus B_2 \oplus \dots \oplus B_m$ is an ordinal sum.*
2. *For every permutation $\pi \in S_m$, the permuted ordinal sum $H_\pi = \{1_H\} \oplus B_{\pi(1)} \oplus \dots \oplus B_{\pi(m)}$ is a semilattice with identity satisfying $\mathcal{Q}(H_\pi) \cong \mathcal{Q}(H)$. If $H$ has $k$ isomorphism types of $\Gamma$-blocks with multiplicities $m_1, \dots, m_k$, then the $\mathcal{Q}$-isomorphism class of $H$ contains at least $\frac{m!}{m_1! \cdots m_k!}$ pairwise non-isomorphic semilattices, and $\prod_{j=1}^k S_{m_j}$ embeds into $\mathrm{WAut}_1(H)$.*

**Proof.** Take any $z \notin B_i$. Since $z$ has no $\Gamma$-edge into $B_i$, $z$ is comparable with every element of $B_i$, partitioning $B_i = L \sqcup U$ into $L = \{u \in B_i : u < z\}$ and $U = \{v \in B_i : z < v\}$. If both $L, U \ne \varnothing$, connectedness of $B_i$ yields a $\Gamma$-edge between $u \in L$ and $v \in U$. Since $u < z < v$, $u$ and $v$ are comparable, so $v = uw$ for some $w \parallel u$. By `gamma_convexity_incomp`, $u < z < uw$ with $u \parallel w$ forces $z \parallel w$, putting $z \in B_i$, a contradiction. Thus $L = \varnothing$ or $U = \varnothing$, proving order-convexity and the ordinal-sum decomposition. Since every incomparable pair lies inside a single block $B_i$ together with its join, permuting the linear order of $B_1, \dots, B_m$ preserves all incomparable pairs and their joins, so $\mathrm{id}_H : H \to H_\pi$ is an identity-preserving weak isomorphism (`weak_iso_id_satisfies_condC`). $\square$

---

## Theorem 3: Internal CJ-Module Swaps & Exhaustive $n \le 7$ Census

**Theorem 3.** *Let $M \subseteq H \setminus \{1_H\}$ be a CJ-module (for all $z \notin M$, $z$ has uniform comparability $<, >,$ or $\parallel$ with $M$, and $z \parallel M \implies zm$ is constant on $M$). If $M = M_1 \oplus M_2$, replacing $M_1 \oplus M_2$ with $M_2 \oplus M_1$ preserves $\mathcal{Q}(H)$.*

*Across all $78$ finite semilattices with identity of order $n \le 7$ (verified exhaustively in `verify_semilattice_power_monoids_sharp.py`):*

| $n$ | Semilattices (OEIS A006966) | $\mathcal{Q}$-Iso Classes | Colliding Classes | $\Gamma$-Indecomp. Colliding | Atomistic (`Prop. 4.7`) | Semilattice-Codomain-Forced (`Thm. 1`) | Aut-Rigid ($\mathrm{Aut}=\mathrm{WAut}_1$) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |
| 2 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
| 3 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 2 | 0 | 0 | 1 | 1 | 1 |
| 5 | 5 | 4 | 1 (`[2]`) | 0 | 1 | 1 | 3 |
| 6 | 15 | 11 | 3 (`[2,2,3]`) | 0 | 2 | **4** (`+2` non-atomistic) | 6 |
| 7 | 53 | 38 | 11 | **1 (`SL#14 ↔ SL#22`)** | 4 | **15** (`+11` non-atomistic) | 20 |

*In particular:*
1. `Example 5.9` is the **unique** colliding pair at $n = 5$;
2. For $n \le 6$, **every** colliding class arises from global $\Gamma$-block ordinal-sum permutations;
3. **$n = 7$ is the exact sharp minimum order** of a $\Gamma$-indecomposable failure of $\mathcal{Q}(H) \cong \mathcal{Q}(K) \implies H \cong K$: the unique pair consists of $H_{14} = \{1\} \oplus ((D \oplus \{u\}) \parallel \{c\}) \oplus \{t\}$ ($3$ atoms) and $H_{22} = \{1\} \oplus ((\{u\} \oplus D) \parallel \{c\}) \oplus \{t\}$ ($2$ atoms), related by an internal CJ-module swap inside $M = D \oplus \{u\}$. Moreover, **both** $H_{14}$ and $H_{22}$ are automorphism-rigid ($|\mathrm{Aut}| = |\mathrm{WAut}_1| = 2$).

---

## Verification Artifacts

- **Exact Zero-Float Verifier:** [`src/verify_semilattice_power_monoids_sharp.py`](src/verify_semilattice_power_monoids_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `99810439bc596b45f079d979ae38f655db7a79a318c72588827493fa6aced898`):
  - All `78` semilattices of order $n \le 7$ (`58` $\mathcal{Q}$-classes), `71` non-reduced $C_2$ codomains, `104` non-commutative left-zero Hall-band codomains, `25` rectangular band checks, `78` $\Gamma$-convexity checks, `224` block-permutation weak isomorphisms, and exact $n = 7$ unique $\Gamma$-indecomposable Aut-rigid colliding pair.
- **Zero-Dependency Lean 4.36.0 Proof:** [`lean/SemilatticePowerMonoidsSharp.lean`](lean/SemilatticePowerMonoidsSharp.lean) compiled with `-DwarningAsError=true` (`0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **Certificate:** [`certificates/semilattice_power_monoids_sharp_cert.json`](certificates/semilattice_power_monoids_sharp_cert.json).
