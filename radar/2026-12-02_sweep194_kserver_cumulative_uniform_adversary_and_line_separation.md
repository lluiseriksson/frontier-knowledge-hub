# Radar Sweep #194 — Time-Optimal k-Server on the Line: Uniform-Count Randomized Upgrade, Line-Cycle Separation & Floating-Phase Barrier (arXiv:2611.40928)

- **Target:** Hannah Schwede, *Logarithmic Bounds for the Time-Optimal k-Server Problem on the Line with Cumulative Requests* (arXiv:2611.40928).
- **Contribution #183:** `contributions/2026-12-02_kserver-cumulative-uniform-adversary-line-cycle-separation-and-bellman-barrier/`
- **Opportunity:** `OPP-2026-12-02-218`
- **Key Results:**
  1. Exact Minimax Distribution Theorem: sup_Q (inf_{E[S]<=1} Pr[Q>S])/E[Q] = 1/2 uniquely at Q ~ Unif[0, 2]; discrete Yao adversary Q ~ Unif{1..2*ceil(b/m)} yields Phase 1 randomized lower bound 1/(2*alpha*D(2*alpha+1)) ln k > 1*ln k (4.437x at alpha=1, 4.575x at c=7/4, 2.851x at alpha=2, > 2.000x for all alpha >= 1), halving the fixed-alpha randomized/deterministic gap.
  2. Exact Continuous Line-Cycle Separation: two-request proof V_3(x) >= 2 + |x_2| >= 2 matched by asymmetric (-1, 0, +1/2) proves V_3* = 2 > 11/6 = H(3) (ratio 3 > 17/6 at k=4); four-request extension proves V_4* >= 9/4 > 25/12 = H(4) at k=5.
  3. Exact Floating-Phase Even-Grid Barrier: Bellman potential V(theta) = |2*theta - 1| proves exact asymptotic amortized constant C* = 2 for every floating-phase even-grid algorithm.
- **Verification:** Pure-Q Python (`AST 0/0/0`, `SHA256-16: ff50e7e9bd40bec9`, `0.58s`) + Lean 4.36.0 (`7/7` theorems, `0 Classical.choice`, `1.86s`).
