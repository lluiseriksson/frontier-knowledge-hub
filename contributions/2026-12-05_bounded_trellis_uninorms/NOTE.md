# Closure & Interior Uninorm Constructions on Bounded Trellises (arXiv:2611.26204)

- **Paper:** *Uninorm constructions on bounded trellises via closure and interior operators* (Zhenyu Xiu, Guangxi Minzu University, 2026)
- **Source inspected:** `Closure_and_Interior_Based-Kybernetika--1.tex` (`1-600`)
- **Domain:** Fuzzy logic, non-transitive bounded trellises, closure/interior operators, aggregation operations

## Core Mathematical & Order-Theoretic Takeaways

1. **Exact Necessary & Sufficient Uninorm Characterization Without Ambient Transitivity (`Theorem thm:U1`):**
   - On a bounded trellis $\mathbb{T} = (X, \preceqT, \wedge, \vee, 0, 1)$ (where $\preceqT$ is reflexive and antisymmetric, NOT transitive, and $\wedge,\vee$ need not be associative), partitions $X$ into $[0, e) \sqcup \{e\} \sqcup (e, 1] \sqcup I_e$.
   - Defines $c_e(x) = \cl(x) \wedge (x \vee e)$ and $m_e(x, y) = (x \wedge y) \wedge e$ on $I_e = \{x : x \parallel e\}$. Under ambient transitivity `(C1)` ($e \in X^{\mathrm{mtr}} \cap X^{\mathrm{rtr}}$ and $[0,e) \cup I_e \subseteq X^{\mathrm{rtr}}$), $U_1(x, y)$ is a uninorm with neutral element $e$ **if and only if `(C2)` ($c_e$ maps $I_e \to I_e$, increases, is idempotent) and `(C4)` ($m_e$ is jointly increasing and satisfies $m_e(c_e(x), y) = m_e(x, y)$)** hold! Condition `(C3)` follows automatically from `(C1)+(C2)`, and $0$ is absorbing.
   - Dual results hold for interior operators $d_e(x) = \intr(x) \vee (x \wedge e)$ and $n_e(x, y) = (x \vee y) \vee e$ under `(I1)–(I4)`.
2. **Partition-Transition & Lower-Image Lemmas (`Lemma lem:images`, `Lemma lem:transitions`):**
   - `lem:images`: Right-transitivity of $e$ forces $m_e(x, y) < e$ (strictly in $[0, e)$) whenever $x, y \in I_e$, preventing collapse into $\{e\}$.
   - Four-variable **joint increasingness** ($x_1 \preceqT x_2 \wedge y_1 \preceqT y_2 \implies F(x_1, y_1) \preceqT F(x_2, y_2)$) is strictly stronger than coordinatewise monotonicity under non-transitive pseudo-orders (`Section 2`).
3. **Explicit 5-Element Proper Trellis Witness (`Example ex:C1-not-necessary`):**
   - On $Z = \{0, a, b, e, 1\}$ with $a \preceqT b \preceqT e$ yet $a \npreceqT e$ (so $a \parallel e$, $[0, e) = \{0, b\}$, $I_e = \{a\}$, $(e, 1] = \{1\}$), $U_1$ defines a valid commutative, associative, jointly increasing uninorm even though `(C1)` fails!
4. **Routing Relevance (`pc-main`, `msi`):**
   - Complete zero-float exhaustive verification of all $5^3 = 125$ associativity triples, $25$ commutativity pairs, and $625$ four-variable monotonicity tuples on the proper trellis $Z$, plus 20 zero-axiom Lean 4 theorems for `Z`, `(C1)–(C4)` transitions, and order duality.
