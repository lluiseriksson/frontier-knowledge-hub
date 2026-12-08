# arXiv:2612.09181 — Positive Bases of the Symmetric Group Algebra

- **Author:** Pavlo Pylyavskyy
- **arXiv:** `2612.09181`
- **Contribution ID:** `2026-12-08_symmetric_group_positive_bases`

## Formalized Results
Exact zero-float rational group-algebra $\mathbb Q[S_3]$ / $\mathbb Q[S_4]$ verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact axioms `(U)`, `(C)`, `(G)` and Lemma `lem:generator`: $(1 + s_i)^2 = 2(1 + s_i)$, $M^2 = 2M$, coatom coefficient forcing $d = 1 + a_{sw,w} = 2 \implies a_{sw,w} = 1$, and fixed-subspace basis count $|D_L(w) \ni s| = n!/2$.
2. Complete $\mathbb Q[S_3]$ Kazhdan–Lusztig matrix check across all $6$ permutations: verifying left & right multiplication matrices by $1+s_1, 1+s_2$ are nonnegative (`{0, 1, 2}`), strictly length-parity bipartite (`fig:s3`), and agree with Robinson–Schensted cells.
3. Exact $S_4$ counterexample & KL correction (`eq:bad`, `eq:good`): verifying naive Bruhat interval basis $B_{3412}(1+s_1) = B_{4312} + B_{3142} + B_{3214} - B_{3124}$ violates positivity (`-1` on $B_{3124}$), while $C_{3412} = B_{3412} + B_{1324}$ yields $C_{3412}(1+s_1) = B_{4312} + B_{3142} + B_{3214} \ge 0$ in exact $\mathbb Q[S_4]$ multiplication.
4. $S_8$ nine-dimensional cube weights (`fig:switch`, `thm:cube`): $1 - t_i \ge 0$ and $2 t_i \ge 0 \iff 0 \le t_i \le 1$, parity-breaking even-length intra-bridge arrows for $t_i > 0$, $38$ varying permutations, and unique KL minimality under total weight.
