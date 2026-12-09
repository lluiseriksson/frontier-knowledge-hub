# ACuRe: Adaptive Curvature-Aware Rewiring for Heterophilic Node Classification (`arXiv:2612.10670`)

- **Cycle:** `#2489` | **Contrib:** `#20994` | **Sweep:** `#23165`
- **Opportunity ID:** `OPP-2026-12-09-22691`
- **Domain:** `Discrete Graph Curvature & Heterophilic Topology Rewiring (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_augmented_forman_ricci_curvature.py`](./verify_augmented_forman_ricci_curvature.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e1e167472a25381eb946cd39eb6fc477d6f215e67a758e0c6295d2deb6ae9732`
- **Lean 4.36.0 Module:** [`lean/AugmentedFormanRicciCurvature.lean`](./lean/AugmentedFormanRicciCurvature.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies augmented Forman-Ricci curvature 4 - d_u - d_v + 3*tau + 2*q4 monotonicity, joint score balance s_B+s_D = 2*alpha*c, and edge preservation.

- Verified 3 exact-Q augmented Forman-Ricci curvature bounds, bridge/delete joint score conservation, and graph edge rewiring checks
- Formalized 20 Init-only Lean 4.36.0 theorems including afrc_triangle_boost, joint_score_sum, and rewire_edge_balance (ALL_ZERO_BAD)
