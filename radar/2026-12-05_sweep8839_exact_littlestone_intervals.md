# Sweep #8839 — Exact Littlestone Dimensions of Intervals and Their Unions (`arXiv:2611.28727`, Cycle #611)

- **Date:** 2026-12-05
- **Paper:** *How many mistakes does it take to learn an interval? Exact Littlestone dimensions of intervals and their unions*, `arXiv:2611.28727` (`Online Learning Theory, Littlestone Dimension & Game-Tree Combinatorics`)
- **Contribution:** [#8532 — `contributions/2026-12-05_exact_littlestone_intervals/NOTE.md`](../contributions/2026-12-05_exact_littlestone_intervals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8869` | **Lemma ID:** `LEM-2026-12-05-333315970`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 2784 exact switch-budget, game-tree, and threshold checks PASS (`EVEN_BUDGET_REGIMES`, `THM_MAIN_EXACT_RANGE`, `GAME_TREE_VERIFIED`); Lean 4.36.0 `ExactLittlestoneIntervals.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `7a01f20e689272e5247727f82745abcb84b0077e77ba9f8913afaf1fef7eb4e7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Universal Three-Regime Switch-Budget Recurrence (`thm:general`, `thm:switch`):** Establishes $Q_k(d) = d+1$ ($d \le k$), $2d - k + 1$ ($k \le d \le \lceil 3k/2 \rceil + k - 1$), $2Q_k(d-k)$ otherwise, yielding even-budget closed form $Q_{2j}(3j+2jt+i) = (4j+2i+1)2^t$.
**Exact Interval Threshold Formula (`thm:main`, `cor:asym`):** Proves $\mathrm{Ldim}(\mathrm{Int}_m) = \max(2\lfloor\lg\frac{4(m+1)}{7}\rfloor, 2\lfloor\lg\frac{2(m+1)}{5}\rfloor+1)$, with explicit separation vs. wait-then-binary-search ($4 < 5$ already at $m=7$, sub-optimal on $50,847 / 10^5$ domains).
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 2,784 exact exhaustive game-tree and regime checks covering $m \in [3, 2500)$, $\mathrm{Int}_m$, $C_{n,2}$, and $U_2(m)$.
