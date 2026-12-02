# Colored Shape-Wilf Equivalence: Exact $\mathrm{NE} \ge_{\mathrm{st}} \mathrm{SW}$ Stochastic Dominance, Infinite Bipartite Equivalence ($|A| = |B|$ IFF), Sharp Minimal Separating Board Orders & $S_3$ Triple Obstruction (`arXiv:2611.41438`)

- **Target paper:** Tigran Arsenyan & Vít Jelínek, *Shape-Wilf Equivalence for Colored Patterns*, `arXiv:2611.41438v1` (2026-11-30).
- **Author:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave M).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Extensions

Arsenyan & Jelínek (`arXiv:2611.41438`) classified all singleton $r$-colored patterns of size $\le 3$ (19 classes, separated on `(6,6,6,6,6,4)` in `Table 2`) and all pairs of size-2 colored patterns (19 classes, separated on `(6,6,6,6,4,3)` in `Table 3`), using `Theorem 2.8` (equidistribution of $\mathrm{SW}, \mathrm{SE}, \mathrm{NW}$) and two single-purpose 2-color lemmas (`Lemmas 4.2` and `4.3`). They explicitly noted in `Section 5` that they had not yet explored general families or minimal separating thresholds, and left the $(\mathrm{NW}, \mathrm{SE})$ joint symmetry as a commented-out unproved remark.

We establish four sharp structural theorems answering all of these directions:

1. **Exact Stochastic Dominance $\mathrm{NE} \ge_{\mathrm{st}} \mathrm{SW}$ & Sharp $2^{n-1}$ Block-Square Equality Theorem (Theorem 1):**
   For any admissible Ferrers board $F = (\lambda_1 \ge \dots \ge \lambda_n)$ with $a_j = \lambda_j - n + j \ge 1$, let $P_{\mathrm{NE}}(F; x) = \sum_{T \in S_F} x^{\mathrm{NE}(T)}$ and $P_{\mathrm{SW}}(F; x) = \prod_{j=1}^n (x + a_j - 1)$, and define the survival-gap polynomial $\Delta_F(x) := (P_{\mathrm{NE}}(F; x) - P_{\mathrm{SW}}(F; x)) / (x - 1)$. Using column-1 deletion on indecomposable boards ($a_1 = 1$, $a_j \ge 2$ for $j \ge 2$) and the telescoping product identity $\sum_{k=2}^{n-1} \prod_{j=2}^{k-1} b_j \prod_{j=k+1}^n (b_j - 1) = \prod_{j=2}^n b_j - \prod_{j=2}^n (b_j - 1) - \prod_{j=2}^{n-1} b_j$, we prove the exact inductive recurrence
   $$\Delta_F(x) = x\,\Delta_{F^{(n)}}(x) + \sum_{k=1}^{n-1} \Delta_{F^{(k)}}(x) + \left[\prod_{j=1}^{n-1}(x + a_j - 1) - \prod_{j=1}^{n-1}(x + a_{j+1} - 2)\right].$$
   Since the Ferrers monotonicity $\lambda_j \ge \lambda_{j+1}$ is equivalent to $a_j - 1 \ge a_{j+1} - 2$ (with equality iff $\lambda_j = \lambda_{j+1}$), every factor in the first product dominates the corresponding factor in the second by $\lambda_j - \lambda_{j+1} \ge 0$. Hence:
   - $\Delta_F(x) \in \mathbb{Z}_{\ge 0}[x]$ for **every** Ferrers board $F$, proving full stochastic dominance $\mathrm{NE} \ge_{\mathrm{st}} \mathrm{SW}$ and universal Class I $\ge$ Class II domination $|S_F^r(\{12_{RR}, 12_{RB}\})| \ge |S_F^r(\{12_{RR}, 12_{BR}\})|$ for all $r \ge 2$;
   - Equality $\Delta_F(x) \equiv 0 \iff \mathrm{NE} \overset{d}{=} \mathrm{SW}$ holds **if and only if** $F$ is a direct sum of square boards — of which there are **exact count $2^{n-1}$** among all $C_n$ admissible Ferrers boards of order $n$!

2. **Infinite Bipartite Color-Separation Equivalence & Sharp $|A| = |B|$ IFF Theorem (Theorem 2 — Generalizing `Lemma 4.3`):**
   For any disjoint nonempty color subsets $A, B \subseteq [r]$ with $|A| = \alpha, |B| = \beta$, define
   $$Q_{A,B} := \{12_{ab}, 21_{ab} : a \in A, b \in B\}, \qquad P_{A,B} := \{12_{ca} : c \in A \cup B, a \in A\}.$$
   - **Equivalence IFF:** $Q_{A,B} \swilf[*] P_{A,B}$ **if and only if $\alpha = \beta$**!
   - When $\alpha = \beta = m$: top-row insertion into a board with top row length $d$ gives $m(q+1) + m(d-q) = m(d+1)$ valid insertions independent of the number $q$ of $B$-rooks in the leftmost $d-1$ columns, matching $P_{A,B}$ identically and yielding the **exact closed-form product formula**
     $$|S_F^{2m}(Q_{A,B})| = |S_F^{2m}(P_{A,B})| = m^n \prod_{j=1}^n (\lambda_j - n + j + 1)$$
     for every Ferrers board $F$, and full equivalence $Q_{A,B} \swilf[*] P_{A,B} \swilf[*] \{21_{ac}\} \swilf[*] \{21_{ca}\}$ for all $r \ge 2m$ by `Lemma 2.1`.
   - When $\alpha \ne \beta$: strictly separated already on the $2 \times 2$ square board with exact avoider gap $|S_{(2,2)}^{\alpha+\beta}(P_{A,B})| - |S_{(2,2)}^{\alpha+\beta}(Q_{A,B})| = \alpha(\beta - \alpha) \ne 0$.
   - Similarly, for `Lemma 4.2`, the natural $r$-color generalization $P_{\mathrm{NE}}(r) = \{12_{Rc} : c \in [r]\}$ vs $Q = \{12_{RR}, 21_{RR}\}$ fails for every $r \ge 3$ with exact $2 \times 2$ gap $r - 2 > 0$.

3. **Sharp Minimal Separating Board Order Theorem for `Tables 2 & 3` (Theorem 3):**
   - **19 size-2 pair classes (`Table 3`):**
     - Across ALL $14$ Ferrers boards of order $4$ collectively, only `17/19` classes separate: `{IV, V}` and `{XVII, XVIII}` are completely indistinguishable on every board of order $\le 4$.
     - Across ALL $42$ Ferrers boards of order $5$, **only** the two **symmetric** boards `{(5,5,5,4,3), (5,5,5,5,4)}` separate `IV` from `V`, whereas **only** the asymmetric transpose-conjugate pair `{(5,5,5,4,4), (5,5,5,5,3)}` separates `XVII` from `XVIII` (because `XVII^t = XVIII` forces $|S_F^r(\mathrm{XVII})| = |S_F^r(\mathrm{XVIII})|$ on every symmetric board $F = F^t$!). Because these two board sets are **disjoint**, **no single order-5 board can separate all 19 classes** (max `18/19` on `(5,5,5,5,3)`), proving **order 6 is minimal possible** for a single separating board (`Table 3`), while the 2-board order-5 family `{(5,5,5,5,3), (5,5,5,5,4)}` already achieves `19/19`!
   - **17 size-3 singleton classes (`Table 2`):** On order 4, max single-board separation is `2/17`; on order 5, max single-board separation is `9/17` (`(5,5,5,5,4)`) and even no pair of order-5 boards separates all 17 classes (`0/861` pairs), while all 42 order-5 boards collectively separate `17/17` — proving **order 6 is minimal possible** for a single witness board in `Table 2` as well.

4. **Minimal $S_3$ Triple-Symmetry Obstruction on `(3,3,2)` & Rook-Equivalence Non-Invariance (Theorem 4):**
   - While all three pairwise distributions $(\mathrm{SW},\mathrm{SE})$, $(\mathrm{SW},\mathrm{NW})$, and $(\mathrm{NW},\mathrm{SE})$ are symmetric on all 63 Ferrers boards of orders $2..5$, the joint triple $(\mathrm{SW},\mathrm{SE},\mathrm{NW})$ **fails $S_3$-symmetry already on the minimal non-square board $F = (3,3,2)$** (`4` placements: `(1,3,3)` occurs once vs `(3,1,3)` zero times).
   - Unlike $(\mathrm{SW},\mathrm{SE})$, neither $\mathrm{NE}$ nor $(\mathrm{NW},\mathrm{SE})$ is determined by the rook multiset $\{a_j\}$ alone: explicit minimal rook-equivalent counterexamples are `(4,3,3,2)` vs `(4,4,2,2)` ($a = (1,1,2,2)$, separating $\mathrm{NE}$ at order 4) and `(5,5,4,4,3)` vs `(5,5,5,3,3)` ($a = (1,2,2,3,3)$, separating $(\mathrm{NW},\mathrm{SE})$ at order 5).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** `src/verify_colored_shape_wilf_sharp.py` (`python -W error`, AST zero-float audit `0/0/0`).
- **Lean 4.36.0 formalization:** `lean/ColoredShapeWilfSharp.lean` (`lean -DwarningAsError=true`, `8/8` headline theorems with `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free theorems).
