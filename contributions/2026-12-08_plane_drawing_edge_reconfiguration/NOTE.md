# Reconfiguration of Plane Drawings by Edge Redrawing (`arXiv:2612.11306`)

- **Cycle:** `#1861` | **Contrib:** `#18372` | **Sweep:** `#19868`
- **Opportunity ID:** `OPP-2026-12-08-19898`
- **Domain:** `Computational Geometry & Graph Drawing (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_plane_drawing_edge_reconfiguration.py`](./verify_plane_drawing_edge_reconfiguration.py) — `CHECKS=29`, `OVERALL: ALL PASS`, `CERT_SHA256=d50b768ec7fff01016bfe3fc563a904ec4b95dcc8c6411402b0930b57cb7a0ea`
- **Lean 4.36.0 Module:** [`lean/PlaneDrawingEdgeReconfiguration.lean`](./lean/PlaneDrawingEdgeReconfiguration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Ito et al. matching reconfiguration criterion [cross(e, R, B)] in <e>, uncrossed lens sequence decomposition, and inductive B-locality invariance.

- Verified exact rational 2D segment orientation/crossing counters on valid vs 2-crossing arcs, Z_2 crossing parity conservation, and monotone lens-count drops
- Formalized 20 Init-only Lean 4.36.0 theorems for B-locality inductive invariance, lens count decrements, Jordan mod-2 parity invariance, and 2D orientation antisymmetry (ALL_ZERO_BAD)
