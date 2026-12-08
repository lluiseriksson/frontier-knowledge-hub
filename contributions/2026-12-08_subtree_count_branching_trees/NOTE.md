# Notes on arXiv:2612.08541 — Maximal Subtree Counts in Trees with Given Segment Sequence & Multiple Branching Vertices

- **arXiv ID:** `2612.08541`
- **Title:** *Number of Subtrees in Trees with a Given Segment Sequence and multiple Branching Vertices*
- **Domain:** Extremal Graph Theory / Enumerative Combinatorics (`math.CO`)

## Core Mathematical Structure Verified

1. **Exact Extremal Subtree Formula for Two Branching Vertices (`Th:Main2`):**
   For a nonincreasing segment sequence $\ell_1 \ge \ell_2 \ge \dots \ge \ell_m \ge 1$ ($m \ge 5$), among all trees $\mathcal{T}^{\ge 2}(\ell_1,\dots,\ell_m)$ having at least two branching vertices, the maximal number of subtrees is attained by attaching $\ell_1,\dots,\ell_{m-3}$ pendant segments at vertex $v$ ($\deg v = m - 2$), $\ell_{m-2}, \ell_{m-1}$ at vertex $u$ ($\deg u = 3$), and joining $u, v$ by the shortest segment $\ell_m$:
   $$N_{\max} = \prod_{i=1}^{m-1}(\ell_i + 1) + \ell_m\left(\prod_{i=1}^{m-3}(\ell_i+1) + (\ell_{m-2}+1)(\ell_{m-1}+1)\right) + \sum_{i=1}^m \frac{\ell_i(\ell_i+1)}{2} - \ell_m.$$

2. **Segment-Swap Factorization & Three-Branching Regime Switch (`Eq:ForT`, `Th:MainBr3`):**
   Swapping two branching segments $c_1 < c_2$ (`Eq:ForT`) yields exact difference factorization:
   $$N(T') - N(T) = (c_2 - c_1)(C - A)(B - 1) > 0 \qquad (c_2 > c_1,\ C > A,\ B > 1),$$
   forcing $c_2 \le c_1$ at the optimum. For $m \ge 7$ and $\ge 3$ branching vertices (`Th:MainBr3`), the extremal configuration switches precisely at the quadratic threshold $(\ell_{m-2}+1)(\ell_{m-3}+1) + \ell_{m-1} \gtrless \ell_{m-5} + 1$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_subtree_count_branching_trees.py` (`python -W error`, pure integer DP subtree enumerator matching `N_max` identically against `Th:Main2`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/SubtreeCountBranchingTrees.lean` (`20` constructive `Init`-only theorems in `namespace SubtreeCountBranchingTrees`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
