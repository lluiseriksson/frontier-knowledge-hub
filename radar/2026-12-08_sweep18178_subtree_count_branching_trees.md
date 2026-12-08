# Sweep #18178 — Extremal Subtrees in Branching Trees (`arXiv:2612.08541`, Cycle #1506)

- **Date:** 2026-12-08
- **Paper:** *Number of Subtrees in Trees with a Given Segment Sequence and multiple Branching Vertices*, `arXiv:2612.08541` (`Extremal Graph Theory / Enumerative Combinatorics (math.CO)`)
- **Contribution:** [#17006 — `contributions/2026-12-08_subtree_count_branching_trees/NOTE.md`](../contributions/2026-12-08_subtree_count_branching_trees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18208` | **Lemma ID:** `LEM-2026-12-08-333316865`
- **Verification:** **CLEAN PASS** — python -W error verify_subtree_count_branching_trees.py -> CHECKS=46/46, OVERALL: ALL PASS; lean -DwarningAsError=true SubtreeCountBranchingTrees.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `0119da6eabbb2752efd3d16287b964c29198aa08c0e3e40c59de1d89ce5b573b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rooted-DP verification of Th:Main2 closed formula N_max across realized extremal trees B(l1..lm)
Exact segment-swap algebraic factorization N(T') - N(T) = (c2 - c1)(C - A)(B - 1) > 0 forcing shortest bridge l_m
Strict dominance over suboptimal longest-bridge embeddings and Th:MainBr3 quadratic regime tie witness
