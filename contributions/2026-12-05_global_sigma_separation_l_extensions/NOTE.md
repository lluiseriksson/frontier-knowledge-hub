# Cycle #566 — Global $\Sigma$-Separation and Fixed-Level $\Pi$-Uniformization over $L$ (`arXiv:2611.37334`)

- **Paper:** *Global $\Sigma$-separation and fixed-level $\Pi$-uniformization in forcing extensions of $L$*
- **Author:** Stefan Hoffelner (TU Wien)
- **arXiv ID:** `2611.37334` (`math.LO`, local source `papers/2611_37334/Cumulation-revised_25_.tex`, 5769 lines)
- **Domain:** Descriptive Set Theory / Forcing over $L$ / Projective Hierarchy

## 1. Main Results Audited

1. **Global Projective Separation Without Large Cardinals (`Main Theorem 1`):**
   - Constructs a single cardinal-preserving set-forcing extension $V_{\mathrm{sep}}$ of $L$ satisfying $\mathrm{CH}$ and $\forall n \geq 3,\; \forall a \in \R,\; \mathrm{Sep}(\Sigma^1_n(a))$, while both $\Sigma^1_k$- and $\Pi^1_k$-uniformization fail for all $k \geq 3$ (`Corollary cor:models`).
   - Breaks the dichotomy between $V = L$ (where $\Sigma^1_n$-separation fails for all $n \geq 2$) and Projective Determinacy (where $\Sigma^1_n$-separation fails for all even $n$).
2. **Fixed-Level $\Pi^1_n$-Uniformization Over $L$ (`Main Theorem 2`):**
   - For every fixed integer $n \geq 3$, produces a cardinal-preserving set-forcing extension $V_n$ of $L$ satisfying $\mathrm{CH}$ and $\mathrm{UP}(\Pi^1_n)$ (hence $\mathrm{UP}(\Pi^1_n(a))$, $\mathrm{Red}(\Pi^1_n)$, $\mathrm{Sep}(\Sigma^1_n)$, and $\mathrm{UP}(\Sigma^1_{n+1})$, with $\neg\mathrm{Sep}(\Pi^1_n)$ via `Prop. prop:duality`), eliminating the $n-3$ Woodin cardinals previously needed above level $3$.
3. **Tree-Node Quantifier Alternation Coding & Certificates (`Sec. 6` & `Sec. 7`):**
   - Defines higher coding predicates $D_3(d) \iff \Phi_1((d,0,0))$ and $D_{j+1}(d) \iff \exists t\,\neg D_j(e_j(d,t))$ via disjoint recursive injections $e_j$ (`eq:common-decoder`).
   - Assigns reals $a(v^\frown u) = e_{k-2}(a(v),u)$ to tree nodes $v$ of level $k > 4$ with evaluator $T_4(v) \iff \neg D_3(w(v))$, $T_{k+1}(v) \iff \forall u\,\neg T_k(v^\frown u)$, yielding exact alternation equivalence $T_k(v) \iff \neg D_{k-1}(a(v))$ and separator predicate $S^j_i(p,d,x) \iff D_j(c(j,p,d,x,i))$ (`eq:s:decoder`–`eq:s:separators`).
4. **Well-Founded Level-$k$ Assignments & Product Localization (`Def. 2.2`, `Lem. 3.3`, `Lem. 3.4`, `Def. 7.1`):**
   - Uses finite almost-disjoint coding approximations $(r, R) \in [\omega]^{<\omega} \times D^{<\omega}$ over independent Suslin trees $\vec{S}$ (`Definition definitionadcoding`) with global coding-area freshness and well-founded assignment triples $H = (K, R, F)$ ordering $H' \preceq H$ to make possibility stage-independent.

## 2. Verification Artifacts

- `verify_global_sigma_separation_l_extensions.py`: Pure-stdlib zero-float verification over finite descriptive-set-theory implication lattices ($\mathrm{UP} \implies \mathrm{Red} \implies \mathrm{Sep}$ duality), almost-disjoint coding partial-order extensions $(r, R)$, multi-level tree-node evaluators $T_k(v) \iff \neg D_{k-1}(a(v))$ through level $k=7$, well-founded assignment DAGs $H = (K, R, F)$, and disjoint cover product localization $C_1 = J_a \setminus J_{a \land b}$.
- `GlobalSigmaSeparationLExtensions.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
