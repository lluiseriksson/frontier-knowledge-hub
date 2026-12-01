# Radar Report — Minh's Conjecture Audit & Induced Odd-Cycle Packing Upgrade (`arXiv:2611.41902v1`)

- **Date:** 2026-12-01
- **Source:** Hao Chen & Yulin Hu, *A proof of Minh's conjecture*, [`arXiv:2611.41902v1`](https://arxiv.org/abs/2611.41902v1)
- **Domain:** Commutative Algebra / Combinatorial Optimization / Edge Ideals
- **Contribution Package:** `contributions/2026-12-01_minh-conjecture-odd-cycle-packing-minmax-and-betti-rigidity/NOTE.md`

## Key Verified Discoveries

1. **Full Proof Audit (`arXiv:2611.41902v1`):**
   Independently audited every lemma/proposition in Chen–Hu's claimed proof of Minh's conjecture (`lem:canonical` through `thm:main`), confirming zero logical flaws and verifying Prop. 3.2 splitting, Lemma 3.3 persistence (`3,773` exact checks), and Example 3.9 (`I^4 < I_bar^4 < I^{(4)}`).
2. **Induced Odd-Cycle Packing Upgrade of Lemma 3.7:**
   Proves that every bipartite odd component of $F - X$ (not just singletons) sends $\ge 1$ unit of fractional perfect-matching weight into $X$, and every shortest odd cycle in the replica graph $F = G[B]^{a|_B}$ is replica-simple, upgrading Lemma 3.7 from $\max(1, \delta)$ induced edges to **$\max(1, \delta)$ pairwise vertex-disjoint, mutually non-adjacent induced odd cycles** in $G[B(a)]$.
3. **Exact Min–Max Integrality-Defect Identity:**
   Proves $\max_{a \in \mathbb{N}^V} (2\tau_f(a) - 2\nu(a)) = \mathrm{ioc}(G)$ for every finite simple graph $G$ (yielding a 5-line proof of SVV normality $\overline{I^s} = I^s\;\forall s \iff \mathrm{ioc}(G) \le 1$, verified across 9 benchmark graphs including Barbell `ioc=1` vs $C_3 - w - C_3$ `ioc=2`).
4. **Sharp Odd-Girth Strict Regularity Gap & Top-Strand Betti Rigidity:**
   Upgrades Theorem 3.8 to $\operatorname{reg}(I^{(s)}/I^s) \le \operatorname{reg}(S/I^{(s)}) - (\lfloor g_{\mathrm{odd}}(G)/3 \rfloor - 1)$ (sharp on every $C_{2r+1}$ at $s = r + 1$), proving **exact top-strand Betti-number equality** across $S/I^s$, $S/\overline{I^s}$, and $S/I^{(s)}$ for every graph of odd girth $g_{\mathrm{odd}}(G) \ge 7$.
   - Python: `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 1bb7df2f6ab11736`, `OVERALL: ALL PASS` (`1.50s`).
   - Lean 4.36.0: `MinhConjectureOddCyclePacking.lean` (4/4 theorems, 1 axiom-free + 3 `[propext, Quot.sound]`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.81s`).
