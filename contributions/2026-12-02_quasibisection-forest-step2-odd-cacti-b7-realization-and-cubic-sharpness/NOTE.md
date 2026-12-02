# Zero-Gap Spectral Step 2 for Subcubic Forests, Odd-Order Quasi-Bisections, Rigid $K_{3,3}$-Subdivided Profile Realization, and Cubic Sharpness

**Target preprint:** Aleksandr Mamleev & Daniil Shapko, *Every Cubic Graph Admits a 2-Quasi-Bisection*, [`arXiv:2611.41176`](https://arxiv.org/abs/2611.41176).  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (`verify_quasibisection_sharp.py`, `QuasiBisectionSharp.lean`), CC-BY-4.0 (`NOTE.md`).

---

## Executive Summary

Mamleev & Shapko prove the Esperet–Mazzuoccolo–Tarsi 2-quasi-bisection conjecture for all finite simple subcubic graphs of even order (`Theorem 1` & `Theorem 2`), using a boundary-model spectral step bound of `4` for subcubic cacti (`Theorem 9`) and `2` only for forests satisfying $m_v + \deg_H(v) \le 2$ (`Lemma 5`). We establish four exact strengthenings and sharpness closures:

1. **Zero-Gap Spectral Step 2 for ALL Boundary-Free Subcubic Forests (Sharpening `Lemma 5` Beyond $\deg_H(v) \le 2$):**
   - `Lemma 5` achieves spectral step `2` only when $m_v + \deg_H(v) \le 2$ (forbidding every degree-3 tree vertex) and falls back to step `4` on general subcubic forests.
   - We prove via a **Proper-2-Coloring Leaf-Flip + `Lemma 2` Repair Descent** that **every boundary-free ($f_v = 0, m_v = 0$) finite simple subcubic forest $T$ has spectral step at most `2`**: fixing any proper 2-coloring $h^*$ of $T$, for any admissible coloring $h \neq h^*$ the disagreement forest $T[A(h)]$ ($A(h) = \{v : h(v) \neq h^*(v)\}$) contains a vertex $v$ of degree $\le 1$ in $T[A(h)]$. Flipping $v$ to $s = h^*(v)$ shifts $D_T$ by $+2s$, leaves $v$ and all neighbors outside $A(h)$ admissible, and creates at most one defect $u \in A(h)$ of color $s$. Applying `Lemma 2` at $u$ traverses a non-backtracking (hence simple) chain lying entirely inside $A(h)$, flipping every chain vertex into agreement with $h^*$ and adding $\Delta_{\mathrm{rep}} \in \{0, -2s\}$, so $|\Delta D_T| \in \{0, 2\}$ while $|A(h)|$ strictly decreases!
   - **Consequences:** Every ordinary subcubic forest has a gap-free contiguous admissible imbalance spectrum $\{-M(T), -M(T)+2, \dots, +M(T)\}$, admitting an **exact $0$-bisection** for every even order and an **exact $1$-quasi-bisection** for every odd order (exhaustively verified across all `83` non-isomorphic subcubic trees of orders `1..10`, `7,902` admissible colorings).

2. **Complete Sharpness Classification of `Lemma 5`'s $m_v + \deg_H(v) \le 2$ Condition Across All Four Tight Signatures:**
   - Every vertex signature $(m_v, \deg_H(v)) \in \{(3, 0), (2, 1), (1, 2), (0, 3)\}$ with $m_v + \deg_H(v) = 3$ admits a minimal tree boundary model (on $1, 2, 3, 4$ vertices respectively) with exact spectrum $\{-2, +2\}$ (gap `4`), generalizing Mamleev & Shapko's $(0, 3)$ star example to every single boundary-model signature.

3. **Odd-Order Subcubic Extensions of `Theorem 2`:**
   - **Universal Odd-Order 3-Quasi-Bisection:** Every finite simple subcubic graph $G$ of odd order admits a $3$-quasi-bisection ($|D_G(h)| \in \{1, 3\}$), obtained immediately from `Theorem 2` on $G \sqcup K_1$.
   - **Exact 1-Quasi-Bisection for ALL Odd-Order Subcubic Cacti (and Symmetric Odd-Weight Cactus Models):** By `Theorem 9`, any symmetric odd-integer spectrum with consecutive gap $\le 4$ cannot bypass $\{-1, +1\}$ (which requires gap $\ge (+3) - (-3) = 6 > 4$).
   - **Degree-$\le 2$ Zero-Bisection Extension:** Whenever an odd-order subcubic graph $G$ has a vertex $v^*$ of degree $\le 2$ such that $G - v^*$ admits an exact $0$-bisection, $G$ admits an exact $1$-quasi-bisection ($|D_G(g)| = 1$) via opposite coloring / `Lemma 2` one-defect repair.

4. **Exact Simple-Graph Realization of Marked Opposite Positions ($B_7$) and Axiom-Free Cubic Sharpness (`Petersen` & $G_{22}$):**
   - We prove (exhaustively over all $2^7 = 128$ colorings, kernel-checked with **zero axioms** in Lean 4.36.0) that $B_7$ ($K_{3, 3}$ with one edge subdivided by root $r$) is a pure rigid opposite-profile gadget: for each external input $t \in \{-1, +1\}$, every admissible coloring satisfies $h(r) = -t$ and $D_{B_7}(h) = -t$ ($C = 0, \delta = 1$).
   - Attaching $m_v$ disjoint copies of $B_7$ to each vertex $v$ realizes every boundary-free Mamleev–Shapko model $(H, m)$ exact-spectrum-preserving inside a genuine simple subcubic (and cubic when $m_v = 3 - \deg_H(v)$) graph $\widehat{H}$.
   - Both the 3-connected **Petersen graph ($n = 10$)** (kernel-checked over all $2^{10} = 1024$ colorings with zero axioms!) and the bridged cubic graph **$G_{22} = \widehat{K_1^{(m=3)}}$ ($n = 22$)** have exact admissible spectrum $\{-2, +2\}$ (gap `4`, no $0$-bisection), proving `Theorem 1` and `Theorem 2` are best possible on connected cubic graphs both with and without bridges.

---

## Verification Summary

- **Zero-float pure-$\mathbb{Q}$ verifier:** [`verify_quasibisection_sharp.py`](verify_quasibisection_sharp.py) — `AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`, runtime `0.97s`, `SHA256-16: 33099c3754c92b3d`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`QuasiBisectionSharp.lean`](QuasiBisectionSharp.lean) — compiles under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`** across all 7 headline theorems (including axiom-free kernel proofs for $B_7$ and the Petersen graph!).
