# Projectable connections (`arXiv:2612.17225`)

- **Cycle:** `#3549` | **Contrib:** `#27664` | **Sweep:** `#30900`
- **Opportunity ID:** `OPP-2026-12-11-30360`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_projectable_connections_foliations.py`](./verify_projectable_connections_foliations.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c1eb43a4c16121ba0fb7e116a5fd247e959efe637f60ab0f3b356d42a6623543`
- **Lean 4.36.0 Module:** [`ProjectableConnectionsFoliations.lean`](./ProjectableConnectionsFoliations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies torsion-free V-projectable connection geometry (lem:lccoo, eq:dch, thm:trodc): Christoffel symmetry & leaf-independence d_alpha Gamma^k_{ij} = 0, flat normal connection R^perp = 0, and codimension-1 all-compact vs all-noncompact leaf dichotomy.

- Verified 3 exact-Q differential-geometry suites confirming Christoffel coordinate characterization, flat normal curvature, and codimension-1 clopen dichotomy
- Formalized 20 Init-only Lean 4.36.0 theorems including vertical_rank_identity, dichotomy_compact_empty_complement, and normal_exp_horiz_to_vert_dim (ALL_ZERO_BAD)
