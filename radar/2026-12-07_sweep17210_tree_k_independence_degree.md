# Sweep #17210 — Tree k-Independence Bound (`arXiv:2612.06361`, Cycle #1428)

- **Date:** 2026-12-07
- **Paper:** *On the generalized k-independence number in trees with maximum degree at most Delta*, `arXiv:2612.06361` (`math.CO, cs.DM`)
- **Contribution:** [#16098 — `contributions/2026-12-07_tree_k_independence_degree/NOTE.md`](../contributions/2026-12-07_tree_k_independence_degree/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17240` | **Lemma ID:** `LEM-2026-12-07-333316787`
- **Verification:** **CLEAN PASS** — verify_tree_k_independence_degree.py verified greedy algorithm duality alpha_k + tau_k = n and piecewise f(Delta, k) equality across 252 parameter triples (SHA-256 `b93fcd2f98c1abe7f7577d2dc333f5363a3933aa2063a7ccd8f4558df1b87204`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized extremal block cap `blockMax delta k = (delta - 1)(k - 1) + 1`, `blockMax_ge_k`, `treeUpperBound_le_n`, `dualitySum`, and exact `ceilDiv_exact_mult` in zero-axiom Lean 4.36.0.
- Verified exact agreement between `ceil/floor((Delta - 1)(k - 1)n / ((Delta - 1)(k - 1) + 1))` and `n - p` / `n - p - 1` across `252` `(Delta, k, n)` triples (`thm:upper!`).
- Verified greedy subtree decomposition algorithm outputs `[7, 3]` on 10-vertex degree-3 chain and `[5, 2]` on `P_7` (`thm:mis`).
