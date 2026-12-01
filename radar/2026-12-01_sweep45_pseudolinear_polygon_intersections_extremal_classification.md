# Knowledge-Scout Radar Report — Sweep #45 (Contribution #52 / `OPP-2026-12-01-60`)

- **Date (UTC):** `2026-12-01`
- **Target:** Egor Bakaev, *The maximum number of intersections of two pseudolinear polygons*, `arXiv:2611.37919v1` (settling the 2022 Ackerman–Keszegh–Rote pseudolinear conjecture & 1993 Dillencourt–Mount–Saalfeld conjecture)
- **Contribution Directory:** [contributions/2026-12-01_pseudolinear-polygon-intersections-extremal-classification/](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_pseudolinear-polygon-intersections-extremal-classification/NOTE.md)

## Executive Summary

We audited `arXiv:2611.37919v1` line-by-line, sharpened its central Capacity Bound (Lemma 5) into an **exact parametric double-gadget capacity law**, proved **uniqueness & sharpness** of the surviving-forest constant $k_{\text{surv}} = 7$ ($D_{\text{surv}} = 1$ uniquely, witnessed by a minimal 12-vertex bipartite tree), derived the **complete extremal transition-graph classification** at equality $X = (m-1)(n-1)+2$ ($c - \mu = 3$), formalized the entire Section 3 combinatorial upper-bound architecture + Star-or-Triangle dichotomy in pure zero-`Classical.choice` Lean 4.36.0 (**8/8 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, 1 literally 0-axiom constructive theorem + 2 `rfl`-certified `[propext]` theorems), and constructed explicit closed-form exact-$\mathbb{Z}$ straight-sided realizations in **strict general position** across all parity classes plus multi-triangle systems ($k = 3, 4$).

## Key Verified Deliverables

1. **Exact Parametric Double-Gadget Capacity Law:**
   $$k \le \mu(U) + \min(\mu(U), 2D) + \mathbf{1}_{D \ge 1} + 6 \le 2\mu(U) + 7,$$
   with $k_{\text{surv}} = 7 \iff (D_{\text{surv}} = 1 \wedge k_P = 4 \wedge k_Q = 4)$ and $k_{\text{surv}} \le 6$ for both $D_{\text{surv}} = 0$ and $D_{\text{surv}} \ge 2$; sharpness certified by a 12-vertex bipartite tree (`forest_k7_tree_witness_zero_axiom`) and a 12-vertex $D_{\text{surv}} = 0$ forest witness.
2. **Extremal Classification at $c - \mu = 3$:**
   - $s = 1$ (star + triangle) forces $c \le 6$ (gap $\ge 2$ for $c \ge 7$);
   - $s = 2$ (two distinct stars) forces $c \le 7$ (gap $\ge 2$ for $c \ge 8$);
   - Pure-gadget common star ($D = 0$) forces $c \le 5$ (hence **every** $D = 0$ extremal pair has $c \le 7$);
   - Large extremal configurations ($c \ge 8$) must be common stars $H \cong K_{1, c-1}$ with $\sum_{V \ne U} \mu(V) \le 1$ (at most one cyclic leaf component) and $D \ge \lceil (c - 6)/2 \rceil$ double gadgets at center $U$.
3. **Explicit Exact-$\mathbb{Z}$ Strict-General-Position Realizations:**
   - Odd–Odd Star-of-David tube zig-zag family: 25/25 pairs ($m, n \in \{3, 5, 7, 9, 11\}$) exact $X = (m-1)(n-1)+2$, $G \cong K_{m-2,1} \sqcup K_{1,n-2} \sqcup K_2$ ($c=3, \mu=0$), $H \cong K_3$, exactly 3 double gadgets;
   - Even–Even (`4..8`, $X = mn$), Even–Odd (`4..8 × 3..7`, $X = m(n-1)$), and multi-triangle ($k = 3 \implies 18$, $k = 4 \implies 36$) strict-GP realizations, with 5 headline instances (`(3,3)`, `(5,5)`, `(4,4)`, `(4,3)`, 3-triangles) certified by `rfl` in Lean 4.
4. **Verification Receipts:**
   - Python: `verify_pseudolinear_intersections.py` — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: c7bb12305c5cc0d5`, `OVERALL: ALL PASS`.
   - Lean 4.36.0: `PseudolinearIntersections.lean` — EXIT 0 (`-DwarningAsError=true`), 8/8 theorems, `0 Classical.choice`.

## Open Frontier Follow-Up
- Determine whether any geometric (straight-sided or pseudolinear) extremal pair $(P, Q)$ with $c \ge 8$ and $D \ge \lceil (c - 6)/2 \rceil$ actually exists, or whether geometric realizability of double gadgets in a star forces a constant upper bound on $c$ even when $D > 0$.
