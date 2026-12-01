# Frontier Radar — Proper Edge-Weightings of Bipartite Multigraphs (`arXiv:2611.41853v1`)

- **Paper:** Péter Madarasi & Márton Szeidemann, *Proper edge-weightings of bipartite multigraphs*, [`arXiv:2611.41853v1`](https://arxiv.org/abs/2611.41853v1) (2026).
- **Contribution Package:** `contributions/2026-12-01_bipartite-edge-weighting-degenerate-ab-phase-diagram/`
- **Core Question:** Madarasi & Szeidemann characterize connected bipartite multigraphs failing $\{a,b\}$-edge-weighting as *odd multi-cacti* whenever $ab(a+b)\neq 0$. What happens on the degenerate algebraic boundary $ab(a+b)=0$, i.e. $\{0,1\}$ ($a=0$) and $\{-1,+1\}$ ($a+b=0$)?

## Key Discoveries & Machine-Verified Artifacts

1. **Universal 2-Weight Odd-Multi-Cactus Impossibility:** Every odd multi-cactus fails **every** 2-weight set $\{a,b\}\subset\mathbb{Z}$ (not just $ab(a+b)\neq 0$), and green-bundle pasting preserves the odd-bipartition invariant $|A|=|B|\equiv 1\pmod 2$.
2. **Exact $\{0,1\}$-Path Dichotomy:** $P_n$ admits a proper $\{0,1\}$-edge-weighting iff $n\not\equiv 2\pmod 4$, whereas $P_n$ passes both $\{-1,+1\}$ and $\{1,2\}$ for all $n\ge 3$ (explicit period-4 patterns), cleanly separating $a=0$ from both $a+b=0$ and $ab(a+b)\neq 0$.
3. **Leaf-Pinning Equality Gadget & Infinite $\{-1,+1\}$ Obstruction Families:** Over $\{-1,+1\}$, a single leaf on a degree-3 vertex forces its two non-leaf edges to be equal. Chaining this gadget yields two infinite non-odd-multi-cactus families — simple trees $T_t$ ($4t+6$ vertices, $t\ge 0$, starting at `DoubleStar(2,2)`) and leaf-pinned even cycles $C_{2k}^{\mathrm{pin}}$ ($4k-2$ vertices, $k\ge 2$) — both passing $\{0,1\}$ and $\{1,2\}$ while failing $\{-1,+1\}$.
4. **Complete 4-Quadrant Phase Diagram:** Realizes all four admissible quadrants `(T,T,T)`, `(T,T,F)`, `(T,F,T)`, `(F,F,F)` across `({1,2}, {-1,1}, {0,1})` with exact zero-float Python (`SHA256-16: 526c4fd009c55bdd`, `AST 0/0/0`) and zero-`Classical.choice` Lean 4.36.0 (`BipartiteEdgeWeightingPhaseDiagram.lean`, 5/5 headline theorems).

## Follow-Up Opportunities
- Complete structural classification of connected bipartite graphs failing $\{-1,+1\}$ beyond the $T_t$ and $C_{2k}^{\mathrm{pin}}$ leaf-pinning families (e.g., whether every minimal non-odd-multi-cactus $\{-1,+1\}$-obstruction contains a forced equality-gadget spine).
- Complete structural classification of odd-bipartition ($|A|,|B|$ both odd) bipartite multigraphs failing $\{0,1\}$ beyond $P_{4k+2}$.
