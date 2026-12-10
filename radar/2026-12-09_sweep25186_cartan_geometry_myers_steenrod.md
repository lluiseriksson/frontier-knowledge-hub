# Sweep #25186 — A Myers-Steenrod type theorem for Cartan geometries (`arXiv:2612.10007`, Cycle #2730)

- **Date:** 2026-12-09
- **Paper:** *A Myers-Steenrod type theorem for Cartan geometries*, `arXiv:2612.10007` (`Differential Geometry, Cartan Geometries & Myers-Steenrod Automorphisms (math.DG)`)
- **Contribution:** [#22750 — `contributions/2026-12-09_cartan_geometry_myers_steenrod/NOTE.md`](../contributions/2026-12-09_cartan_geometry_myers_steenrod/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25091` | **Verifier SHA-256:** `16f8f99cd5f812e0fbe3de5f41333bcf92c02f501e9dd317d5399054e7e1c111`
- **Verification:** **CLEAN PASS** — `python -W error verify_cartan_myers_steenrod.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CartanGeometryMyersSteenrod.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 5 monotone reparameterization nodes, upper-triangular coset invariance (13/5), and arc-length Jacobian conservation (7/2)
- Formalized 20 Init-only Lean 4.36.0 theorems including reparam_strictly_increasing, cosetShift_conjugation, and arc_length_jacobian_cancel (ALL_ZERO_BAD)
