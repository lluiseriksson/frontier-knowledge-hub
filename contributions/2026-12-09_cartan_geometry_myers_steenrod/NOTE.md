# A Myers-Steenrod type theorem for Cartan geometries (`arXiv:2612.10007`)

- **Cycle:** `#2730` | **Contrib:** `#22750` | **Sweep:** `#25186`
- **Opportunity ID:** `OPP-2026-12-09-25091`
- **Domain:** `Differential Geometry, Cartan Geometries & Myers-Steenrod Automorphisms (math.DG)`
- **Python Verifier (`-W error`):** [`verify_cartan_myers_steenrod.py`](./verify_cartan_myers_steenrod.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=16f8f99cd5f812e0fbe3de5f41333bcf92c02f501e9dd317d5399054e7e1c111`
- **Lean 4.36.0 Module:** [`lean/CartanGeometryMyersSteenrod.lean`](./lean/CartanGeometryMyersSteenrod.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies arc-length reparameterization s(t) monotonicity, coset conjugation n*H(g) = H(g*(g^-1 n g)), and Cartan speed Jacobian cancellation.

- Verified 3 exact-Q suites covering 5 monotone reparameterization nodes, upper-triangular coset invariance (13/5), and arc-length Jacobian conservation (7/2)
- Formalized 20 Init-only Lean 4.36.0 theorems including reparam_strictly_increasing, cosetShift_conjugation, and arc_length_jacobian_cancel (ALL_ZERO_BAD)
