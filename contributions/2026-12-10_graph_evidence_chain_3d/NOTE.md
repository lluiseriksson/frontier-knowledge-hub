# GEC: Graph-Guided Evidence Chain for Zero-Shot 3D Understanding (`arXiv:2612.08437`)

- **Cycle:** `#3311` | **Contrib:** `#25896` | **Sweep:** `#28882`
- **Opportunity ID:** `OPP-2026-12-10-28787`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_graph_evidence_chain_3d.py`](./verify_graph_evidence_chain_3d.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4a54610d8ad0a34cbf13725d71eb9b4fef371b13c703f1b0fdeb94bfec3ad8da`
- **Lean 4.36.0 Module:** [`GraphEvidenceChain3d.lean`](./GraphEvidenceChain3d.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bipartite attribute view filtering P_t <= V_ij^{raw} <= Views (CameraReady2027.tex), cross-view object identity congruence o_u^t = o_{u'}^{t'} => n_u^t = n_{u'}^{t'}, and exact scale consistency product ratio_diff * ratio_inv = 1 with ratio 1201/601.

- Verified 3 exact-Q 3D scene-graph suites confirming bipartite evidence filtering, referential congruence, and multiplicative area-ratio symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including chain_transitivity_views, area_pos_with_eps, and multi_view_discrepancy_triangle (ALL_ZERO_BAD)
