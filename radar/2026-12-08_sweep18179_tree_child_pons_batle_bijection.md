# Sweep #18179 — Tree-Child Networks & Pons-Batle Words (`arXiv:2612.08509`, Cycle #1507)

- **Date:** 2026-12-08
- **Paper:** *A bijection between tree-child networks and the Pons-Batle words*, `arXiv:2612.08509` (`Phylogenetic Combinatorics / Bijective Enumeration (math.CO)`)
- **Contribution:** [#17007 — `contributions/2026-12-08_tree_child_pons_batle_bijection/NOTE.md`](../contributions/2026-12-08_tree_child_pons_batle_bijection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18209` | **Lemma ID:** `LEM-2026-12-08-333316866`
- **Verification:** **CLEAN PASS** — python -W error verify_tree_child_pons_batle.py -> CHECKS=501/501, OVERALL: ALL PASS; lean -DwarningAsError=true TreeChildPonsBatleBijection.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `883c8b90477a8b0445b459efb9844c225feb7b1ae2ad3515038a58d1d5542d23`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact stack-automaton implementation Phi_aux mapping augmented Pons-Batle words C(X,r) into labeled auxiliary multigraphs A(X,r)
Exhaustive verification across n=2..4 of prefix monotonicity, increasing 2nd/3rd occurrence orders, and 2n+r-1 arc balance
2-edge-colored involution intertwining Phi J_P = J_A Phi producing strictly even alternating cycles for parity cancellation
