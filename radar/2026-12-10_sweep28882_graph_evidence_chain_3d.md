# Sweep #28882 — GEC: Graph-Guided Evidence Chain for Zero-Shot 3D Understanding (`arXiv:2612.08437`, Cycle #3311)

- **Date:** 2026-12-10
- **Paper:** *GEC: Graph-Guided Evidence Chain for Zero-Shot 3D Understanding*, `arXiv:2612.08437` (`Computer Vision and Pattern Recognition (cs.CV)`)
- **Contribution:** [#25896 — `contributions/2026-12-10_graph_evidence_chain_3d/NOTE.md`](../contributions/2026-12-10_graph_evidence_chain_3d/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28787` | **Verifier SHA-256:** `4a54610d8ad0a34cbf13725d71eb9b4fef371b13c703f1b0fdeb94bfec3ad8da`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_evidence_chain_3d.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphEvidenceChain3d.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3D scene-graph suites confirming bipartite evidence filtering, referential congruence, and multiplicative area-ratio symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including chain_transitivity_views, area_pos_with_eps, and multi_view_discrepancy_triangle (ALL_ZERO_BAD)
