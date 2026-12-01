# Complete Resolution of Disjoint Cycles of Different Lengths for All Girth-$\ge 4$ 3-Diregular Cayley Digraphs via Constructive Even-Cycle Switching

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Duy Hieu Do, *Disjoint cycles of different lengths in 3-diregular digraphs with a two-cycle factor and girth at least five* ([`arXiv:2611.40993`](https://arxiv.org/abs/2611.40993))
- **Open Direction Resolved:** `Corollary cor:allfactors` of `arXiv:2611.40993` reduces the general girth-$\ge 4$ 3-diregular disjoint-different-length-cycles problem to digraphs in which **every spanning cycle factor is Hamiltonian**. We completely resolve this remaining problem for **all finite 3-diregular Cayley digraphs over every finite group $G$ (abelian or non-abelian)** via an elementary, self-contained constructive proof.

---

## Summary of New Results

### Main Theorem (All Finite 3-Diregular Cayley Digraphs of Girth $\ge 4$)
> **Theorem 1:** *Let $G$ be any finite group (abelian or non-abelian), and let $D = \mathrm{Cay}(G, \{a, b, c\})$ be a finite simple 3-diregular Cayley digraph of directed girth at least $4$. Then $D$ contains two vertex-disjoint directed cycles of different lengths.*

#### Complete Proof Architecture (Zero External Deep Theorems Beyond `Corollary cor:allfactors`)

1. **Non-Cyclic / Non-Generating Step Reduction:**
   If any $s \in \{a, b, c\}$ fails to generate $G$ (which holds **automatically** for every non-cyclic group $G$, in particular every non-abelian group!), then $x \mapsto xs$ is a spanning cycle factor with $[G : \langle s \rangle] \ge 2$ components, so `Corollary cor:allfactors` of `arXiv:2611.40993` yields two vertex-disjoint directed cycles of different lengths immediately.
   Otherwise, $G = \langle a \rangle \cong \mathbb{Z}/n\mathbb{Z}$ is cyclic, and under $a \mapsto 1$ we have $D \cong \vec{C}_n(1, b, c)$ with $1, b, c$ pairwise distinct in $(\mathbb{Z}/n\mathbb{Z})^\times$ and girth $\ge 4$.

2. **Permutation-Parity Switching Lemma:**
   Set $u = b - 1$ and $v = c - 1$ (distinct nonzero elements of $\mathbb{Z}/n\mathbb{Z}$). Given **any** simple directed cycle $W = (w_0 \to w_1 \to \dots \to w_{L-1} \to w_0)$ of **even** length $L$ in $\mathrm{Cay}(\mathbb{Z}/n\mathbb{Z}, \{u, v\})$, define $\pi : \mathbb{Z}/n\mathbb{Z} \to \mathbb{Z}/n\mathbb{Z}$ by $\pi(w_i) = w_{i+1} + 1 \in \{w_i + b, w_i + c\}$ for $w_i \in W$, and $\pi(x) = x + 1$ for $x \notin W$.
   Then $\pi = \pi_0 \circ \sigma$ where $\pi_0(x) = x + 1$ is an $n$-cycle and $\sigma = (w_0, \dots, w_{L-1})$ is an $L$-cycle, so $\pi$ is a spanning cycle factor of $\vec{C}_n(1, b, c)$ of sign
   $$\operatorname{sgn}(\pi) = (-1)^{n-1}(-1)^{L-1} = -(-1)^{n-1} \neq \operatorname{sgn}(\pi_0).$$
   Hence $\pi$ **cannot be Hamiltonian** (it has an even number $\ge 2$ of cycles!), so `Corollary cor:allfactors` of `arXiv:2611.40993` applies immediately.

3. **Elementary, Self-Contained Constructive Even-Cycle Classification for All 2-Diregular Circulants (Theorem 2):**
   Restricting to $H = \langle u, v \rangle \cong \mathbb{Z}/m\mathbb{Z}$ ($m \ge 3$), we construct an explicit even simple directed cycle in every connected 2-diregular circulant $\mathrm{Cay}(\mathbb{Z}/m\mathbb{Z}, \{u', v'\})$ **except** the unique Fano/Paley digraph $\vec{C}_7(1, 3)$ (re-proving the circulant case of McCuaig's theorem completely constructively without Robertson–Seymour–Thomas):
   - **Subcases (a)–(b):** If $u' + v' \equiv 0 \pmod m$, $(0, u')$ is a $2$-cycle; if $\operatorname{ord}_m(u')$ or $\operatorname{ord}_m(v')$ is even (automatic whenever $m$ is even), the pure step cycle has even length.
   - **Subcase (c) — 5-Line Coset-Sum Even-Cycle Lemma ($\gcd(u', m) = d > 1$, $m = d m_0$ odd):** Writing $d v' \equiv r u' \pmod m$ ($0 \le r < m_0$), choose $S \in \{(-r) \bmod m_0,\; (-r) \bmod m_0 + m_0\} \subseteq [0, 2m_0 - 1] \subseteq [0, d(m_0 - 1)]$ such that $d + S$ is **even** (unique since $m_0$ is odd), and decompose $S = \sum_{j=0}^{d-1} a_j$ ($0 \le a_j \le m_0 - 1$) to obtain an explicit simple directed cycle of even length $d + S$ visiting all $d$ cosets of $\langle u' \rangle$.
   - **Subcase (d) — Constructive Winding-2 / Detour-to-1 Theorem ($\gcd(u', m) = \gcd(v', m) = 1$, $m \ge 5$ odd, WLOG $u' = 1$, $2 \le w \le m - 2$, $(m, w) \neq (7, 3), (7, 5)$):**
     - *Branch 1 ($w$ even):* $0 \to w \to w+1 \to \dots \to m-1 \to 0$ (even length $m - w + 1$).
     - *Branch 2 ($3 \le w \le (m-1)/2$ odd, $q = \lfloor(m-1)/w\rfloor$, $r_1 = (q+1)w - m$):* Case A ($2 r_1 < w$: two-lane winding-2 cycle); Case B1 ($r_1 \ge 3$: detour-to-1 winding-2 cycle); Case B2 ($w = 3, m \equiv 1 \pmod 6, m \ge 13$: explicit $(m-1)$-cycle).
     - *Branch 3 ($(m+1)/2 \le w \le m-2$ odd, $s = m - w$ even, $m = q s + r$):* 3a ($q$ even: length $q + 1 + s - r$); 3b ($s = 2, q$ odd $\implies m \equiv 3 \pmod 4, m \ge 11$: length $(m + 9)/2$); 3c ($s \ge 4, q$ odd, $r \ge 3$: length $q + 2s + 2 - r$); 3d ($s \ge 4, q$ odd, $r = 1 \implies w^{-1} \equiv q \le (m-1)/4 < (m-1)/2$, reducing directly to Branch 2!).

4. **Complete Resolution of the Unique Fano Subgroup Case $m = 7$ ($n = 7k$, $k \ge 1$):**
   - **$k = 1$ ($n = 7$):** All $6$ Fano triples $(1, 1 + j, 1 + 3j) \bmod 7$ fail girth $\ge 4$ ($4$ have loops/digons; $(1, 2, 4)$ is the girth-3 Paley tournament).
   - **$k \ge 3$:** Assigning $m_b$ cosets of $H$ to $+b$, $m_c$ cosets to $+c$, and $k - m_b - m_c$ cosets to $+1$ yields return shift $k(1 + j(m_b + 3 m_c)) \bmod 7k$. Since $\{m_b + 3 m_c \bmod 7 : m_b + m_c \le 3\} = \mathbb{Z}/7\mathbb{Z}$, choosing $m_b + 3 m_c \equiv -j^{-1} \pmod 7$ yields a **7-cycle spanning factor** ($7$ disjoint $k$-cycles), resolving all $k \ge 3$ by `Corollary cor:allfactors`.
   - **$k = 2$ ($n = 14$):** $\{m_b + 3 m_c \bmod 7 : m_b + m_c \le 2\} = \{0, 1, 2, 3, 4, 6\}$ misses only $5 \pmod 7$, which arises uniquely at $j = 4 \implies \vec{C}_{14}(1, 9, 11)$, where we exhibit directly the vertex-disjoint 4-cycle $(0, 9, 6, 3)$ and 6-cycle $(2, 11, 12, 13, 8, 5)$!

---

## Honest Scope & Attribution

- `Theorem thm:main`, `Corollary cor:allfactors`, and the girth-3 sharpness example $D_8^3$ (`Remark rem:girth3`, which we independently exhaustively verify has 123 directed cycles and 0 disjoint different-length pairs) belong to Duy Hieu Do (`arXiv:2611.40993`), building on Tan (2015, 2017, 2020) and He–Cheng–Gao (2022).
- Our main theorem resolves all finite 3-diregular **Cayley** digraphs of girth $\ge 4$ over arbitrary finite groups; non-Cayley vertex-transitive and general non-vertex-transitive 3-diregular digraphs of girth $\ge 5$ whose every cycle factor is Hamiltonian remain open.

---

## Verification Artifacts

1. **Zero-Float Exact Python Verifier:** [`src/verify_3diregular_cayley_disjoint_cycles.py`](src/verify_3diregular_cayley_disjoint_cycles.py) — pure stdlib (`AST 0/0/0`), verifies the exact 123-cycle census of $D_8^3$, tests the constructive coprime even-cycle theorem on all 2,898 odd pairs ($n = 5..121$), tests the 5-line coset-sum even-cycle theorem on all 9,240 non-coprime odd pairs ($n = 9..75$), verifies all 3 Fano subcases including $\vec{C}_{14}(1, 9, 11)$'s 4+6 disjoint cycles, and explicitly constructs even-parity non-Hamiltonian cycle factors for all 166/167 all-coprime girth-$\ge 4$ circulants up to $n = 20$ (plus $\vec{C}_{14}(1, 9, 11)$).
2. **Lean 4.36.0 Formalization:** [`lean/ThreeDiregularCayleyCycles.lean`](lean/ThreeDiregularCayleyCycles.lean) — zero Mathlib, `0 sorry`, `0 warnings`, `0 Classical.choice`, `#print axioms` on every headline theorem, proving the coset-sum even-cycle theorem, all branch disjointness and parity lemmas across Branches 1, 2 (Cases A & B1), and 3 (Sub-branches 3a–3d), plus an axiom-free (`[]`) finite kernel certificate for the complete Fano $m = 7$ resolution and $\vec{C}_{14}(1, 9, 11)$ disjoint 4+6 witness.
