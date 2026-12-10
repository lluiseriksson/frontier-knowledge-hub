# Sweep #25203 — How Many Different Regular n-gons Can Be Inscribed in a Cube? (`arXiv:2612.09974`, Cycle #2747)

- **Date:** 2026-12-09
- **Paper:** *How Many Different Regular n-gons Can Be Inscribed in a Cube?*, `arXiv:2612.09974` (`Metric Geometry, Inscribed Polygons in Unit Cubes (math.MG)`)
- **Contribution:** [#22767 — `contributions/2026-12-09_regular_ngons_in_unit_cube/NOTE.md`](../contributions/2026-12-09_regular_ngons_in_unit_cube/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25108` | **Verifier SHA-256:** `adebdf197b4f51fe24a5d10bfe13c52fa1049c32099be07f1ff453c76ecbb734`
- **Verification:** **CLEAN PASS** — `python -W error verify_regular_ngons_cube.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RegularNgonsInCube.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering regular triangle/hexagon cube cross-sections, rational Chebyshev frame norm invariance R^2=25, and Tr(TM)<=Tr(M)=5
- Formalized 20 Init-only Lean 4.36.0 theorems including orth_frame_norm_preserve, hex_edge_midpoints_scaled2_sides_eq, and trace_contraction_le (ALL_ZERO_BAD)
