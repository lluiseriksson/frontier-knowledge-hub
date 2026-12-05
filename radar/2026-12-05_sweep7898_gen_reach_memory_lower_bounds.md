# Sweep #7898 — Adam Memory Lower Bounds for Target Sets of Size Two (`arXiv:2611.38855`, Cycle #556)

- **Date:** 2026-12-05
- **Paper:** *Lower Bounds on Adam's Memory in Generalized Reachability Games with Target Sets of Size Two*, `arXiv:2611.38855` (`Graph Games / Generalized Reachability / Memory Lower Bounds`)
- **Contribution:** [#7630 — `contributions/2026-12-05_gen_reach_memory_lower_bounds/NOTE.md`](../contributions/2026-12-05_gen_reach_memory_lower_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7928` | **Lemma ID:** `LEM-2026-12-05-333315916`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=1820`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `6df6fd7fd9455d237db5b28c09b9013d22d69503b9584b2595fbea995663d853`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems machine-checking Neider's pen-and-paper proofs: G_3 topological acyclicity, exhaustive 3-state DFS win, 2-state impossibility over all abstractions, G_5/G_6 post-c invariance & pairwise threat matrices, and padding lemmas
Verified 1,820 pure-stdlib exhaustive checks reconstructing G_3 (17 vertices), G_5 (17 vertices, 10 paths), and G_6 (20 vertices, 12 paths) plus color-padding invariants through k=12
Refutes Fijalkow (2018) acyclic 2-state conjecture (mem >= 3 for k >= 5) and Fijalkow-Horn / Bose et al. 4-state coNP^NP plausibility bound (mem >= 5 for k >= 5, mem >= 6 for k >= 6)
