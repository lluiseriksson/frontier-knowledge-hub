# Cycle #544 — A Machine-Checked Theory of Dynamic Time Warping in Lean 4

- **arXiv:** [`2611.41065`](https://arxiv.org/abs/2611.41065) ([eess.SP])
- **Author:** Srihari Maruthachalam
- **Domain:** Time Series / Dynamic Programming / Formal Verification in Lean 4
- **Slug:** `dtw_lean_formal_theory`

## Paper Summary & Audit Notes

Maruthachalam formalizes Dynamic Time Warping (DTW), global path constraints (`Sakoe–Chiba`), lower bounds (`LB_Kim`, `LB_KimFL`, `LB_Keogh`, `LB_Yi`), and linear-space row DP in Lean 4.36.0 (`1,450` LOC, `105` theorems, `0 sorry`):

1. **Generic Monoid Optimality (`Sec. 3`, `isLeast_table`):** Over any linearly ordered additive commutative monoid $\beta$ (with zero sign assumptions on cell costs $C(i,j)$), the 2D dynamic program `table C m n` equals the exact minimum path cost over `IsWarpingPath` chains and is attained constructively (`exists_pathCost_eq_table`). Setting $\beta = \mathbb{R} \cup \{\top\}$ via `WithTop` handles arbitrary decidable global constraints $R \subseteq \mathbb{N}^2$ without any separate optimality proof—avoiding Mathlib's `sInf empty = 0` pitfall on infeasible regions.
2. **Metric Failures & Two Classical Literature Clarifications (`Sec. 4`):**
   - Formalized symmetry (`table_transpose`), diagonal `DTW(x,x) = 0`, and kernel-checked triangle-inequality counterexamples: `x=(0,0,0), y=(0,0,1), z=(0,1,1)` under $|a-b|$ yields $\DTW(x,z) = 2 > 1 + 0 = \DTW(x,y) + \DTW(y,z)$, and length-1 `(0),(1),(2)` under $(a-b)^2$ yields $4 > 1 + 1$.
   - Caught repeated-cell omission in Keogh–Ratanamahatana (`2005`, §2.1): their continuity + monotonicity conditions allow $(p \to p)$, whereas `Step` equals `continuity /\ monotonicity /\ p != q` (Müller's strict step).
   - Caught `<` vs `\le` off-by-one slip in Keogh–Ratanamahatana (`2005`, Eq. 3): path length obeys $\max(m,n)+1 \le K \le m+n+1$ (`0`-indexed, both attained) or $K \le m+n-1$ (`1`-indexed, attained along matrix boundary).
   - Clarified missing outer square root on `LB_Kim` (p. 3): `(3)` vs `(0)` gives squared distance $9 > 3 = \sqrt{9}$.
3. **Sakoe–Chiba Band & Generalized Lower Bounds (`Sec. 5–6`):**
   - Monotonicity (`dtw_le_dtwRegion`), exactness for $w \ge \max(m,n)$, and exact feasibility criterion $\DTW_w < \top \iff |m - n| \le w$.
   - Unified `LB_KimFL`, `LB_Kim` (for any monotone nonnegative $f(|a-b|)$), `LB_Keogh` over arbitrary global region $R$ and unequal lengths (using `nodup` + column coverage), and `LB_Yi` as the unconstrained instance $R = \mathbb{N}^2$.
4. **Row-by-Row Linear-Space DP (`Sec. 7`):** Proves `dtwFast C m n = table C m n`.

## Verification Artifacts

- [`DtwLeanFormalTheory.lean`](DtwLeanFormalTheory.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_dtw_lean_formal_theory.py`](verify_dtw_lean_formal_theory.py): Pure-stdlib exact integer verifier (`python3 -W error`, zero floats) testing exhaustive warping-path enumeration vs 2D `table` vs linear-space `dtwFast`, Sakoe–Chiba feasibility/monotonicity, `LB_KimFL`/`LB_Kim`/`LB_Keogh`/`LB_Yi`, and triangle counterexamples.
