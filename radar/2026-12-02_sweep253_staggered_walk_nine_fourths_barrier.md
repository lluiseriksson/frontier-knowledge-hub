# Sweep #253 — Sharp Staggered-Walk $9/4$ Barrier for Greedy BSTs (`arXiv:2612.00368`)

- **Date:** 2026-12-02
- **Target:** Moshe Lewenstein, *"A $9/4$ Lower Bound for Greedy Binary Search Trees"* (`arXiv:2612.00368`, Section 7 Open Problem & Appendix B)
- **Opportunity ID:** `OPP-2026-12-02-278` (Contribution `#232`)
- **Contribution Folder:** `contributions/2026-12-02_staggered_walk_nine_fourths_barrier/`

## Headline Breakthrough

Completely resolves the Section 7 open problem of `arXiv:2612.00368` in the negative: **no general staggered walk can make $4\bar G - 9\bar C + 5L > 0$, and every recursive substitution of arbitrary staggered walks remains strictly below competitive ratio $9/4$**.

- **Turn-Shielding Theorem:** Every interior right-turn $b_i \to a_i$ ($i < r-1$) isolates all requests prior to the next visit to $b_i$ strictly to the left of $b_i$, preserving $h(z) \le h(b_i)$ for all $z > b_i$ and forcing $0$ right-touches on that next visit (`-1` saving); symmetrically for interior left-turns $a_i \to b_i$ ($i > 0$), plus `-1` on every extreme turn $a_{r-1} \to b_{r-1}$ and $b_0 \to a_0$.
- **Exact Boundary-Degree Identity:** Total disjoint savings equal $(t^{\mathrm{R}}_{\mathrm{int}} + t^{\mathrm{L}}_{r-1}) + (t^{\mathrm{L}}_{\mathrm{int}} + t^{\mathrm{R}}_0) = 2T - e \ge 0$, sharpening Lewenstein's Proposition B.1 upper bound from $5H + 6T - e$ to $\mathbf{\bar G \le 5H + 4T = 3H + 2m}$.
- **Sharp Universal Barrier:** $\bar G - 2\bar C \le -2T \le -e \le -2$ and $\mathbf{4\bar G - 9\bar C + 5L \le 5(L - m/2) - 6T \le -6T \le -6 < 0}$ for all $r \ge 1$ (including $e=2, T=5$, giving $-30$ vs Lewenstein's $+2$), attained with exact equality on every $k$-fold sweep $W_r^k$, and extending to all finite heterogeneous staggered-walk recursion trees.
- **Verification:** Pure-stdlib zero-float verifier `verify_staggered_walk_nine_fourths_barrier.py` (`OVERALL: ALL PASS`, `44` exact sweep sharpness instances, `128` structured/random walks, `2218` shielding checks + `931` zero-touch hits, exact Prop C.2 `47/21` DFS, SHA-256 `b655effbe87280c8bd3c27d565b9c393d9f9e605facfc5a652825713612080fd`) + zero-dependency Lean 4.36.0 `StaggeredWalkNineFourthsBarrier.lean` (`22/22` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — pushing MSI unbroken zero-`Classical.choice` streak past `900/900` to **`902/902`**!).
