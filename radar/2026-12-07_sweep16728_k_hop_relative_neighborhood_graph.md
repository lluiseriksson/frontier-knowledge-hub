# Sweep #16728 — The k-Hop Relative Neighborhood Graph (`arXiv:2612.07729`, Cycle #1391)

- **Date:** 2026-12-07
- **Paper:** *The k-Hop Relative Neighborhood Graph*, `arXiv:2612.07729` (`cs.CG`)
- **Contribution:** [#15651 — `contributions/2026-12-07_k_hop_relative_neighborhood_graph/NOTE.md`](../contributions/2026-12-07_k_hop_relative_neighborhood_graph/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16758` | **Lemma ID:** `LEM-2026-12-07-333316750`
- **Verification:** **CLEAN PASS** — 77/77 exact squared-integer k-hRNG hierarchy, L_p norm & 3-hop witness checks pass (SHA-256 `46c0061a651130189c5d3ba091c4cdc3c66ae7ef0a8707e23fbdd4a1fc302e14`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact squared-integer metric norm inequalities d_inf^2 <= d_2^2 <= d_1^2 <= 2*d_2^2 <= 4*d_inf^2 (fact:lp-vs-l2) across general-position planar configurations.
- Verified the nested k-hop hierarchy EMST = (n-1)-hRNG <= ... <= 3-hRNG <= 2-hRNG = RNG against Kruskal EMST and BFS hop thresholds.
- Verified 3-hop exclusion witnesses (p', p, q, q') and Kanj-Perkovic-Xia / persistence hop threshold formulas, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
