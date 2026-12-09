# Sweep #23165 — ACuRe: Adaptive Curvature-Aware Rewiring for Heterophilic Node Classification (`arXiv:2612.10670`, Cycle #2489)

- **Date:** 2026-12-09
- **Paper:** *ACuRe: Adaptive Curvature-Aware Rewiring for Heterophilic Node Classification*, `arXiv:2612.10670` (`Discrete Graph Curvature & Heterophilic Topology Rewiring (cs.LG)`)
- **Contribution:** [#20994 — `contributions/2026-12-09_augmented_forman_ricci_curvature/NOTE.md`](../contributions/2026-12-09_augmented_forman_ricci_curvature/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22691` | **Verifier SHA-256:** `e1e167472a25381eb946cd39eb6fc477d6f215e67a758e0c6295d2deb6ae9732`
- **Verification:** **CLEAN PASS** — `python -W error verify_augmented_forman_ricci_curvature.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AugmentedFormanRicciCurvature.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q augmented Forman-Ricci curvature bounds, bridge/delete joint score conservation, and graph edge rewiring checks
- Formalized 20 Init-only Lean 4.36.0 theorems including afrc_triangle_boost, joint_score_sum, and rewire_edge_balance (ALL_ZERO_BAD)
