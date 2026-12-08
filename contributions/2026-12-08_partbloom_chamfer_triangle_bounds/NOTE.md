# PartBloom: Structure First, Detail Blooms (`arXiv:2612.11570`)

- **Cycle:** `#2056` | **Contrib:** `#18567` | **Sweep:** `#20063`
- **Opportunity ID:** `OPP-2026-12-08-20093`
- **Domain:** `3D Part-Level Geometry & Chamfer Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_partbloom_chamfer_triangle_bounds.py`](./verify_partbloom_chamfer_triangle_bounds.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=44d42173e0a713f9f9f1002512d05c71f4021d51967b78b88e30d1d4b79bb83c`
- **Lean 4.36.0 Module:** [`lean/PartbloomChamferTriangleBounds.lean`](./lean/PartbloomChamferTriangleBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bidirectional Chamfer distance symmetry, zero self-distance, forward/backward dominance, and squared-distance separation bounds.

- Verified 8 exact-Q bidirectional Chamfer evaluations, identical-pointset zeros, and forward/backward distance lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including cdPair_symm, cdPair_nonneg, and cdPair_zero_self (ALL_ZERO_BAD)
