# How Many Different Regular n-gons Can Be Inscribed in a Cube? (`arXiv:2612.09974`)

- **Cycle:** `#2747` | **Contrib:** `#22767` | **Sweep:** `#25203`
- **Opportunity ID:** `OPP-2026-12-09-25108`
- **Domain:** `Metric Geometry, Inscribed Polygons in Unit Cubes (math.MG)`
- **Python Verifier (`-W error`):** [`verify_regular_ngons_cube.py`](./verify_regular_ngons_cube.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=adebdf197b4f51fe24a5d10bfe13c52fa1049c32099be07f1ff453c76ecbb734`
- **Lean 4.36.0 Module:** [`lean/RegularNgonsInCube.lean`](./lean/RegularNgonsInCube.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies unit cube equilateral triangle (s^2=2) and midpoint regular hexagon (s^2=1/2), rational orthogonal frame invariance (R^2=25), and trace bound (5).

- Verified 3 exact-Q suites covering regular triangle/hexagon cube cross-sections, rational Chebyshev frame norm invariance R^2=25, and Tr(TM)<=Tr(M)=5
- Formalized 20 Init-only Lean 4.36.0 theorems including orth_frame_norm_preserve, hex_edge_midpoints_scaled2_sides_eq, and trace_contraction_le (ALL_ZERO_BAD)
